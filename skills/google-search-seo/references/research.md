# Research and content extraction

Use [Browser operations](browser.md) for all interaction. The search operators, result behavior and page distinctions below come from the cited files. The collection method, evidence fields, reconciliation and stopping rules are **handbook procedure**.

## 1. Define the question before gathering pages

- For “what appeared on Google?” collect query, surface, language, location, device, observation date, result type, displayed text and linked URL from the supplied or expressly permitted observation. Mark unknown context. A current destination cannot reconstruct an old result.
- For “what does the website say?” start at the known destination if available. A snippet, translated result, AI response or related question is a lead. Open and cite the underlying page. If only the snippet is available, quote or paraphrase it as result evidence and mark the page claim unverified. G028, G030, G033, G034, G039.
- For “is this URL indexed?” use URL Inspection for a managed property. For “how much traffic?” use the relevant Performance report. For “is demand changing?” use Trends alongside Search Console. See [Measurement](measurement.md). A result count answers none of these reliably. G130, G131, G136, G137, G145.
- For a dataset, define the unit (page, product variant, image reference, document version, table row), fields, scope, period, allowed sources and completion condition. When relative links lack a verified origin, retain the observed text or path and flag the missing base. Do not invent a scheme, hostname or canonical destination. Use an explicit unknown for missing values and distinguish it from zero, false and unavailable behind a gate.

### Plan a research run

1. Break the question into factual claims and choose the evidence each would need. For “is this offer available here today?” require the applicable location, variant, date and availability, not just the offer headline. For historical questions require a dated observation from that period.
2. Start with the narrowest permitted source that could answer each claim. Where only manual search is available, supply the operator plus terms, specify the result surface, and identify what to capture. Work on known direct destinations independently. If Google itself is unnecessary, use other available authorized research tools for the requested subject and label the actual source. Never import new Google guidance into the handbook.
3. For each lead record what it could prove. Follow a publisher's correction, dataset landing page or cited original when it bears on the question and is in scope. Count a mirrored press release or machine translation as another copy of the same evidence.
4. Stop when every requested claim has adequate direct evidence and material conflicts are addressed, or when the next step requires unavailable access or exceeds scope. List open claims separately. A fixed number of results cannot establish coverage. If access ends early, report the lowest or highest value **observed** only within the verified set. Never infer a site-wide extreme from the first page or a sort label.

## 2. Choose a search method

G163 § Machine-generated traffic applies even to a short automated query. Without express Google permission, give these as **manual queries** or interpret captures the user provides. Do not have a browser, scraper or script run them. Do not assume a generic search tool produces a Google result.

| Goal | Manual example | Interpret narrowly |
|---|---|---|
| Find pages on a domain | `site:example.com` | Can include subdomains. A bare prefix generally favors a short URL first, with otherwise relatively random order. Never report that order as rank. |
| Check a section or spam lead | `site:https://www.example.com/shop/ boots` | Match the intended scheme, hostname and path prefix. A narrower prefix can return more results. Compare www and non-www deliberately. |
| Find a file | `filetype:pdf annual report` | Check the actual document, response Content-Type if available and extension. Google may fall back to another parser. |
| Find referring pages for an image | In Google Images, `src:https://example.com/media/boot.jpg` | Can return other domains referencing that exact image URL. A match does not establish ownership. |
| Find a precise image size | In Google Images, `site:https://example.com/ imagesize:1200x800` | Width x height. Can also combine with `src:`. Both image operators are Images-only. |

Sources G045, G136–G138. Results are limited by indexing and retrieval. Check typos, scope, date and result surface before interpreting absence. Do not infer exhaustive coverage or deindexing. The linked general operator documentation is outside this collection.

For operator scope see [G136 L13–28](sources/G136-debugging-with-google-search-operators.md), [G137 L15–40](sources/G137-how-to-use-the-site-search.md), [G138 L10–55](sources/G138-google-images-search-operators.md) and [G163 L158–166](sources/G163-spam-policies-for-google-web-search.md).

**If express permission is established for the actual Search operation**, use only its allowed interface and limits. Check surface, visible query field and active filters. Enter the exact query once, verify the displayed query and result state, and distinguish organic text results, image or video modules, related questions and AI citations. Record the observed unit and context. A consent screen, traffic challenge or incomplete load is a blocked observation. Stop at the agreed scope or the first restriction. These mechanics are handbook procedure.

## 3. Follow the evidence

1. Preserve the observed title link, site name, visible URL or breadcrumb, snippet, date and result type separately (G030). Sitelinks can lead to different pages. A featured snippet may jump into a section (G021). Read the heading, surrounding passage and exceptions before attributing the statement.
2. Record the original link and actual final URL separately. Retain meaningful query parameters, fragment locator, locale and variant in your evidence. Record any declared canonical separately. A preferred URL is a signal, and it may omit the exact variant being researched (G086–G088, G152).
3. For an AI response, split the answer into claims. Pair each with the actual supporting link or group if visible. Verify each claim on its destination. Query fan-out may retrieve other pages (G039). A nearby link alone cannot establish that the linked page says everything in the paragraph. Record unmatched claims. For a wrong attribution distinguish feedback on the response from correcting an inaccurate source page.
4. For translated results, compare the original via the visible original-language option. Identify the translation and its language. Preserve original names, units and dates when translation could change meaning. Do not count a translated view as a second independent source (G028). G029 is an ad-network URL conversion guide, not authority to invent an original address.
5. Check publisher, byline, first-hand evidence, method, publication date, last significant update and applicability (G018, G035). Distinguish dates of publication, event, price validity and observation. Prefer the source directly responsible for a specific fact. Trace syndicated copies to their origin where possible. If two credible pages differ, check period, region, scope, version and units. Report both if unresolved.

**Evidence test.** Mark each claim supported, contradicted, qualified or unverified against the specific source. A source may support the number but qualify the timeframe or population. For a supplied screenshot cite its identifier and visible region. For a live page cite the final address and section. Keep a quoted fragment exact, label a translation, and remove sensitive URL tokens from deliverables. If the URL is unsafe to share, retain a safe locator without manufacturing a public link.

**Example.** An AI answer says all plans include telephone support. The linked page's comparison table says “Business only” and the footnote restricts hours by region. Attribute the original claim to the capture, report the plan and region qualification with the table locator, and identify any region still unknown. Do not silently rewrite the capture to match the site. [G039 L10–23 and troubleshooting](sources/G039-attribution-and-factuality-in-search.md) describes corroboration, attribution and issue reporting.

## 4. Extract by content type

| Content | Capture and verify |
|---|---|
| Article or guide | Read the main body under its headings. Keep qualifying footnotes, corrections, author and byline date. Exclude menus, unrelated recommendations, advertising and comments unless requested. Distinguish a claim about a study from the study itself. G002, G018, G035. |
| Table or dataset | Bind each value to row key, parent and child headings, units, scale, period and notes. Preserve ranges and suppressed values. Keep a raw value alongside any conversion. For datasets separate the landing page, creator, provenance, coverage, license if stated and actual distribution URL. A catalog entry alone cannot verify the data rows. G005. |
| Product or location | Record selected SKU or option, location, currency, availability and applicable dates. Compare visible values and structured data separately. If a click changes a variant without a URL change, include the selection path. Flag conflicts without inventing a winner. G010, G027, G148, G152. |
| Discussion or ratings | Keep the original post, reply parent, author, timestamps and quoted material separate. Distinguish customer comments, employer ratings and editorial reviews. Capture count and scale separately from score. G006, G008, G118. |
| Image, video or file | Keep host page, media URL, credit, caption, metadata and visible content distinct. A thumbnail or alt text alone cannot verify the original. For a document cite page, table or section and version. Mark unreadable scans. Do not try to recover redacted material. G009, G023, G045, G053, G106. |
| JavaScript or gated content | Compare initial text with visible rendered content if available. Open permitted tabs or accordions and record selection. Distinguish content reached by a user action from what is visible without interaction. Stop at an access barrier. G089, G094–G096, G125. |

### Prevent silent extraction errors

- Rebuild multi-row headers before reading cells. Join parent and child labels. Carry a merged label only through the span actually shown. Never fill a blank measure from the row above. If a column is hidden on mobile, inspect the supported detail view or export.
- Capture the raw string, locale, scale and currency before conversion. If `1,250` admits two interpretations in context, keep the string and identify the missing convention. Do not replace a suppression marker, range or “from” price with a point estimate.
- For a PDF or spreadsheet compare extracted values with visible row and column boundaries. Check continuations, repeated headers and footnotes. If a document viewer exposes only page one, report that limit. For a scanned or unreadable cell mark uncertainty. Never try to reconstruct redacted content.
- For a variant change verify both the selector and the dependent price, stock or date. If only the selector changed, wait for the corresponding content. On timeout record the variant as unresolved. Never pair a new selection with the previous variant's price.
- Where visible content, static markup, structured data and feed disagree, keep one observation per layer with its timestamp. For a visitor-facing question use the confirmed visible selection. For a markup question report the actual structured value. For a synchronization question compare matched variants on the same basis (G148 L81–97).

### Lists, pagination and infinite scroll

1. Record selected filters, sort, visible total if any, first and last item keys. Collect visible rows before advancing because a later view may replace them.
2. Follow the observed next link, advance one page, or activate a permitted load-more control once. For scrolling use one viewport transition and wait for a changed boundary key or a terminal indicator. Never invent page numbers to access unseen records. G096 and G154 describe publisher URL design.
3. Compare keys and filter state. Merge overlapping rows only on an established identity. Keep separate variants and changed values. Report distinct entities separately from versioned observations. Preserve raw null markers such as a dash until a legend defines them. For duplicated records with conflicting fields retain both observations and flag the conflict. If the ordering shifts, flag possible omissions.
4. Distinguish an identical page after loading from an overlap or revision. Compare page identity and row values as well as IDs. Stop at the requested limit, verified end, confirmed loop, no progress after the browser recovery check, or access barrier. Reconcile unique records, duplicates and gaps with any comparable total. Report a partial sample when completeness cannot be shown.

**Coverage example.** Page A lists 1, 2 and 3. Page B lists the same 3, a revised 2 and a new 4. The next control returns B unchanged. Before that loop there were six row appearances, one exact repeat, five distinct observations and four entities. Retain both versions of 2. Report “four entities observed, site coverage unknown” unless a comparable inventory and completion evidence establish more.

## 5. Return auditable results

For a short answer, put the direct destination and locator beside each material claim. For a larger extraction use fields such as `key | raw value | unit | scope or variant | source URL | heading or row | observed date | status`. Keep calculations distinct and show their inputs. Reopen or compare ambiguous rows and the first and last row of each page against the captured evidence. Remove private data outside the requested scope.

**Worked example, illustrative.** A supplied result reads “From €79.” Its link opens the blue size M at €89. The page declares a canonical without the color parameter. Record €79 as the observed preview, €89 as the visible selected offer, and identify the selected variant and canonical separately. The cheapest current offer remains unknown until the relevant offers are covered or the current minimum is directly established. Do not infer stale markup, an incorrect price or a ranking issue from those observations alone.
