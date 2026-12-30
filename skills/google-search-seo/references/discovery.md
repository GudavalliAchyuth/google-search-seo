# Discovery, links and sitemaps

## Trace the missing route · G033, G034, G040–G048, G056, G153–G154

1. Start with the exact missing URL and intended audience. Is it a public, supported resource that belongs in Search? Compare its response type against G045. For a known URL with an access error go directly to [Crawling](crawling.md).
2. Starting at a known relevant page, follow the path to the target in rendered HTML. Identify the first missing edge. For a store test menu → category → subcategory → product and the next list page. Googlebot generally does not submit search forms or click load-more buttons. A sitemap or Merchant Center feed can supplement a weak path. Fix important internal links.
3. Inspect the element. Prefer `<a href="/shoes/boots">Winter boots</a>` over a click handler on a span. JavaScript-inserted links should render as real anchors with resolvable URLs. Check the actual destination and anchor text out of context. G047 gives no ideal number of links. Use concise, relevant words, meaningful surrounding text and descriptive image alt text for linked images. Avoid stuffed anchors and uninterrupted chains of links. Give each important page a link from at least one other page.
4. Keep URLs descriptive and consistent, with audience-language words, hyphens, necessary percent encoding and conventional `?key=value&key2=value2` parameters. Case matters. Check accidental variants, session IDs, calendar traps and fragments that change primary content. For variants, filters and list pages use [URL identity](identity.md).
5. Confirm the target appears in rendered links from the intended referring page, and test the target independently. Check logs for a crawl and URL Inspection for index evidence. Finding the link establishes a discovery route only.

**Outbound links** (G047, G102, G163). Ordinary editorial citations need no qualification. Prefer `rel="sponsored"` for advertisements and paid placements. `nofollow` remains acceptable for these. Use `ugc` for comments and forum links, optionally combined as `rel="ugc nofollow"`. G102 allows recognizing consistently trusted contributors. Use `nofollow` when other values do not fit and association or following is unwanted. Other pages can still expose that URL. Do not rely on link qualification to keep a page private.

## Decide whether a sitemap helps · G048–G050, G055

Large, new, sparsely linked, media-heavy or news sites may benefit from explicit discovery. A small, comprehensively linked site may need none. G048's roughly 500 pages is illustrative. Check whether the CMS already generates a usable file. For a few managed URLs consider URL Inspection. For many, generate a sitemap from the intended canonical inventory.

1. Choose XML for media, news or localized extensions. A UTF-8 text file has one absolute URL per line and no other text. RSS or Atom feeds usually cover recent content. G049 and G053 discuss video feeds.
2. Use UTF-8 for all formats. For separate device URLs prefer one version, or annotate both as desktop and mobile if listing both ([G049 L79–100](sources/G049-build-and-submit-a-sitemap.md)). Use absolute preferred URLs and XML escaping where applicable (`&amp;` in XML). Compare with internal links, canonical tags and final status. Flag redirects, errors, excluded URLs, duplicate variants and private items. A file outside the root normally covers descendants of its directory unless submitted through Search Console.
3. Split before exceeding **50,000 URLs or 50 MB uncompressed** per sitemap. Gzip does not change the limit. A sitemap index uses `sitemapindex` → `sitemap` → `loc`, at most 50,000 locations ([G050 L65–76](sources/G050-manage-your-sitemaps-with-a-sitemap.md)). No nested indexes. Keep child sitemaps at the same or deeper directory level. The same-site requirement can be waived for cross-site submission under G050. [G050 L18–36](sources/G050-manage-your-sitemaps-with-a-sitemap.md) gives up to 500 index files per site in Search Console.
4. Omit unsupported scheduling promises. Google ignores `priority` and `changefreq`. Use `lastmod` only when consistently accurate for a significant content, structured data or link update. A copyright rollover alone does not count. Use a W3C date or include a time zone when giving a time. An index entry's modification date concerns its sitemap file.
5. For cross-site submission through Search Console, verify ownership of all sites. For centralized hosting via robots.txt, create separate per-site files and reference each site's corresponding full sitemap URL from its own robots.txt. A normal submission may use Search Console, its API or a `Sitemap:` line. Check receipt and processing errors separately (G049, G131).

## Extension checks

| Need | Test before submission |
|---|---|
| Images · G051 | Under each page URL use up to 1,000 `image:image` entries with `image:loc`. For images hosted elsewhere verify both domains in Search Console and allow crawling. Check G051's deprecated fields before reusing templates. |
| News · G052 | Update the existing file. Include only articles created in the last two days. Remove stale news tags or entries. At most one `news:news` per URL and 1,000 per sitemap. Check publication name, language, original publication date and headline. An empty file may be legitimate between stories. |
| Video · G053 | Page `loc` identifies the host page. Include `video:video`, thumbnail location, title, matching description (up to 2,048 characters), and media `content_loc` preferably, or a specific `player_loc`. Keep media or player distinct from the host page. Check Googlebot access, expiration, country restrictions and supported formats. Use the separate mRSS table for that format. |
| Combined · G054, G157 | Declare every used namespace on the root. Associate extensions with the right page. For localized URLs include each version as its own entry with the full alternate set including itself. The child alternate links do not count toward the URL limit ([G157 L157–164](sources/G157-localized-versions-of-your-pages.md)). |

**Video XML conflict.** [G053 L163](sources/G053-video-sitemaps-and-examples.md) describes nesting video records inside `loc`. Follow the examples in [G053 L51–68](sources/G053-video-sitemaps-and-examples.md) and the combination rule in [G054 L44–66](sources/G054-how-to-combine-sitemap-extensions.md). Close `loc` before adding each `video:video` under `url`. For two clips on one page repeat only the video block. Check an actual submission for errors.

```xml
<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9"
        xmlns:video="http://www.google.com/schemas/sitemap-video/1.1">
  <url>
    <loc>https://example.com/repair</loc>
    <video:video>
      <video:thumbnail_loc>https://example.com/chain.jpg</video:thumbnail_loc>
      <video:title>Replace a bicycle chain</video:title>
      <video:description>Measure the chain and close the new link.</video:description>
      <video:content_loc>https://example.com/chain.mp4</video:content_loc>
    </video:video>
  </url>
</urlset>
```

**Verification procedure.** Compare generated counts against the intended inventory, sample the first and last URL of each split and each exceptional template, parse the file and test actual public availability. Inspect errors in the Sitemaps report. Trace a missing URL through discovery, fetching, indexing and selection. Never equate “submitted” with “indexed.”
