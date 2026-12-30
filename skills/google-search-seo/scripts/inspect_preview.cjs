#!/usr/bin/env node
// Trusted loopback previews only. No signed-in profile or automatic site traversal.
'use strict';
const assert = require('node:assert/strict');
const http = require('node:http');
const { chromium, request } = require('playwright');

function preview(value) {
  const u = new URL(value);
  if (u.protocol !== 'http:' || !['127.0.0.1', '[::1]'].includes(u.hostname) ||
      u.username || u.password || u.hash) {
    throw Error('Use an authorized local HTTP preview on 127.0.0.1 or [::1], without credentials or fragment.');
  }
  return u;
}

function excludesWeb(fields) {
  return fields.some(field => {
    let scope = '*';
    return field.toLowerCase().split(',').some(item => {
      const match = item.trim().match(/^([a-z0-9_-]+)\s*:\s*(.*)$/);
      if (match && !['max-snippet','max-video-preview','max-image-preview','unavailable_after'].includes(match[1])) {
        scope = match[1];
        item = match[2];
      }
      return ['*','googlebot'].includes(scope) && ['none','noindex'].includes(item.trim());
    });
  });
}

// Use the same DOM selectors for the inert initial response and the rendered page.
function snapshot(input) {
  const doc = input === null ? document : new DOMParser().parseFromString(input, 'text/html');
  const all = selector => Array.from(doc.querySelectorAll(selector));
  const robots = all('meta[name]').filter(el => ['robots','googlebot'].includes(el.name.toLowerCase()));
  return {
    title: doc.title,
    canonical: all('head link[rel~="canonical" i]').map(el => el.getAttribute('href')),
    robots: robots.map(el => el.content),
    h1: all('h1').map(el => el.textContent.trim().slice(0,160)).slice(0,5),
    links: all('a[href]').length,
    jsonld: all('script[type]').filter(el => el.type.split(';')[0].trim().toLowerCase() === 'application/ld+json').length,
    visibleTextLength: input === null ? (doc.body ? doc.body.innerText.trim().length : 0) : null
  };
}

async function inspect(input, ready) {
  let target = preview(input);
  const origin = target.origin;
  const trace = [], findings = [], visited = new Set();
  const client = await request.newContext({timeout:8000});
  let browser;
  try {
    let response;
    for (;;) {
      if (visited.has(target.href)) throw Error('Redirect loop at ' + target.pathname);
      if (visited.size > 10) throw Error('Local inspection hop budget reached');
      visited.add(target.href);
      response = await client.get(target.href, {maxRedirects:0});
      const status = response.status();
      const values = key => response.headersArray().filter(h => h.name.toLowerCase() === key).map(h => h.value);
      const entry = {path:target.pathname, status, robots:values('x-robots-tag'),
                     link:values('link').filter(value => /\bcanonical\b/i.test(value))};
      trace.push(entry);
      if (![301,302,303,307,308].includes(status)) break;
      const location = values('location')[0];
      if (!location) throw Error('Missing redirect destination');
      const next = new URL(location, target);
      if (next.origin !== origin || next.username || next.password) {
        return {trace, complete:false, findings:['REDIRECT_OUT_OF_SCOPE']};
      }
      next.hash = '';
      target = next;
    }
    const last = trace[trace.length - 1];
    if (last.status !== 200) findings.push('FINAL_STATUS_' + last.status);
    if (excludesWeb(last.robots)) findings.push('HEADER_NOINDEX');
    if (!/^text\/html\b/i.test(response.headers()['content-type'] || '')) {
      return {trace, complete:false, findings:[...findings, 'NOT_HTML']};
    }
    const bytes = await response.body();
    if (bytes.length > 10 * 1024 * 1024) throw Error('Preview exceeds local 10 MiB budget');
    const html = new TextDecoder('utf-8', {fatal:true}).decode(bytes);
    browser = await chromium.launch({channel:process.env.SEO_BROWSER_CHANNEL || undefined, headless:true,
      args:['--disable-background-networking','--disable-sync','--no-first-run']});
    const context = await browser.newContext({offline:true, serviceWorkers:'block', acceptDownloads:false,
      viewport:{width:390,height:844},isMobile:true,hasTouch:true});
    const page = await context.newPage();
    page.setDefaultTimeout(7500);
    const initial = await page.evaluate(snapshot, html);
    let served = false, blocked = 0, failed = 0, scripts = 0, fetched = 0;
    page.on('pageerror', () => scripts++);
    // Replay the exact response. Forward a bounded number of same-origin GETs only.
    await context.route('**/*', async route => {
      const req = route.request(), url = new URL(req.url());
      if (!served && req.isNavigationRequest() && url.href === target.href) {
        served = true;
        return route.fulfill({response});
      }
      if (!req.isNavigationRequest() && ['data:', 'blob:'].includes(url.protocol)) {
        return route.continue();
      }
      if (req.isNavigationRequest() || req.method() !== 'GET' || url.origin !== origin ||
          url.username || url.password || fetched >= 100) {
        blocked++;
        return route.abort();
      }
      fetched++;
      try {
        const res = await client.get(url.href, {maxRedirects:0});
        if (res.status() >= 300 && res.status() < 400) {
          blocked++;
          return route.abort();
        }
        if (res.status() >= 400) failed++;
        await route.fulfill({response:res});
      } catch {
        failed++;
        await route.abort().catch(() => {});
      }
    });
    let readyState = true;
    try {
      await page.goto(target.href, {waitUntil:'load', timeout:12000});
      if (ready) await page.locator(ready).first().waitFor({state:'visible'});
    } catch { readyState = false; findings.push('RENDER_INCOMPLETE'); }
    const rendered = served && page.url() === target.href ? await page.evaluate(snapshot, null) : null;
    if (excludesWeb(initial.robots)) findings.push('INITIAL_NOINDEX');
    if (rendered) {
      if (excludesWeb(rendered.robots)) findings.push('RENDERED_NOINDEX');
      else if (excludesWeb(initial.robots)) findings.push('NOINDEX_REMOVED_BY_JS');
      if (JSON.stringify(initial.canonical) !== JSON.stringify(rendered.canonical)) findings.push('CANONICAL_CHANGED');
      if (initial.title !== rendered.title) findings.push('TITLE_CHANGED');
      if (!rendered.visibleTextLength) findings.push('EMPTY_RENDERED_TEXT');
      if (rendered.links > initial.links) findings.push('JS_ADDED_LINKS');
    } else findings.push('UNEXPECTED_NAVIGATION');
    if (blocked || failed || scripts) findings.push('CHECK_RENDER_DEPENDENCIES');
    return {trace, initial, rendered, findings, complete:Boolean(rendered && readyState && !blocked && !failed && !scripts),
            sample:ready || 'load', resources:{fetched,blocked,failed,scriptErrors:scripts}};
  } finally {
    if (browser) await browser.close();
    await client.dispose();
  }
}

async function selfTest() {
  const hits = [];
  const server = http.createServer((req,res) => {
    hits.push(req.url);
    if (req.url === '/old') return res.writeHead(301, {Location:'/new','X-Robots-Tag':'noindex'}).end();
    if (req.url === '/outside') return res.writeHead(302,{Location:'https://example.invalid/'}).end();
    if (req.url === '/loop') return res.writeHead(302,{Location:'/loop'}).end();
    if (req.url === '/app.js') return res.writeHead(200,{'Content-Type':'text/javascript'}).end(`
      document.querySelector('meta[name="robots"]').remove();
      document.querySelector('link').href='/new';
      document.title='Fertig';
      setTimeout(()=>document.body.innerHTML='<h1>Lieferung</h1><a href="/detail">Details</a>',25);`);
    if (req.url === '/new') return res.writeHead(200, {'Content-Type':'text/html','X-Robots-Tag':['otherbot: noindex','googlebot: nofollow']})
      .end('<title>Start</title><link rel="canonical" href="/old"><meta name="robots" content="noindex"><body><script src="/app.js"></script></body>');
    return res.writeHead(404,{'Content-Type':'text/plain','X-Robots-Tag':'googlebot: none'}).end('Missing');
  });
  await new Promise((ok,fail) => server.once('error',fail).listen(0,'127.0.0.1',ok));
  try {
    const base = 'http://127.0.0.1:' + server.address().port;
    const run = await inspect(base+'/old','h1');
    assert.deepEqual(run.trace.map(r => r.status),[301,200]);
    assert(!run.findings.includes('HEADER_NOINDEX'));
    for (const flag of ['INITIAL_NOINDEX','NOINDEX_REMOVED_BY_JS','CANONICAL_CHANGED','TITLE_CHANGED','JS_ADDED_LINKS']) {
      assert(run.findings.includes(flag), JSON.stringify(run));
    }
    assert(run.complete && run.rendered.h1[0] === 'Lieferung', JSON.stringify(run));
    assert.deepEqual((await inspect(base+'/outside')).findings,['REDIRECT_OUT_OF_SCOPE']);
    assert((await inspect(base+'/missing')).findings.includes('HEADER_NOINDEX'));
    await assert.rejects(inspect(base+'/loop'),/loop/);
    await assert.rejects(inspect('https://example.org/'),/authorized/);
    assert(!hits.includes('/detail'));
    return {passed:true, trace:run.trace, signals:run.findings};
  } finally { server.close(); }
}

if (require.main === module) {
  const [input,selector] = process.argv.slice(2);
  const task = input === '--self-test' ? selfTest() : inspect(input,selector);
  task.then(out => {
    console.log(JSON.stringify(out,null,2));
    if (out.complete === false) process.exitCode = 2;
  }).catch(err => {console.error(err.message); process.exitCode = 2;});
}
