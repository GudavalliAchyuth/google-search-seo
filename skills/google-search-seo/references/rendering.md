# Mobile, JavaScript and rendering

## Compare the same URL in four views · G034, G040–G041, G056, G089, G094–G099, G131

For a trusted local preview, the [mobile comparison](evidence-tools.md) checks the first two views.

**Handbook procedure.** Confirm the evidence is from the public mobile web URL. A native app screen alone cannot establish what Googlebot receives. Pick a distinctive passage, primary action, internal destination and media URL. Record present, absent or unobserved for each in the initial response, public mobile rendering, Google live rendered view where available and indexed evidence. Record any selections made. A page visible after signing in or clicking a tab does not prove a crawler could load it.

1. **Response.** Confirm status, redirect destination, content type, robot headers and HTML before scripts. Check the first invalid head element. G098 lists `title`, `meta`, `link`, `script`, `style`, `base`, `noscript` and `template` as valid. An `img` or `iframe` in the head can cause subsequent metadata to be ignored. Inspect content order and remove invalid markup. Check [robots tags even outside the head](controls.md).
2. **Rendering.** Google queues 200 responses for rendering unless indexing directives intervene. Compare links discovered before and after script execution ([G094 L29–52](sources/G094-understand-javascript-seo-basics.md)). Blocked pages or resources, errors and indexing directives can interrupt this. An app shell needs the resulting content in the rendered HTML. Look for actual DOM text and `a href` links. CSS-generated text is unsuitable for essential information. View the actual HTML alongside screenshots.
3. **Mobile.** Check the content used for mobile-first indexing. Compare headings, body, internal links, title and description, robot rules, structured data with appropriate URLs, accessible images and alt text, and visible video placement. Different layouts and already-loaded accordion content are fine. Content fetched only on tapping, typing or swiping is at risk. Test without interaction first.
4. **Indexed evidence.** Compare crawl date to the release. A corrected live view and an older indexed version can coexist. Request recrawl only if appropriate (G055). If both views are sound, continue to [URL identity](identity.md) and [Ranking](ranking.md).

## If the public browser works but the crawler view fails

| Symptom | Isolate and retest |
|---|---|
| Main text absent initially but present without interaction on mobile and in the Google live view | Record a working render in those tests. Compare indexed date, selected canonical and exclusions before blaming the app shell. |
| Desktop alone shows the answer | Reopen the mobile URL directly with no choices made. If the answer appears only after a tap, distinguish text already in the DOM from data fetched on demand. Retest the delivered mobile version. |
| Works after earlier navigation | Load the deep URL independently. The Web Rendering Service clears cookies and local and session storage across page loads. Provide a usable initial state without prior visits or granted device permissions. See [G095 L89–109](sources/G095-fix-search-related-javascript-problems.md). |
| Blank shell or spinner | Check script and data resource access, errors, response size and compatibility. Use feature detection and fallbacks. Supply an HTTP path for information reliant on WebSockets or WebRTC. Do not equate missing analytics requests with a failed render. |
| Old CSS or JavaScript | Compare resource names and release versions. Fingerprint changed assets. G095 warns the rendering service may ignore caching headers. |
| Missing component content | Check flattened light and shadow DOM and slot placement in rendered HTML. Verify the actual text and links. |
| Route works only after click | Use stable, directly loadable paths and History API navigation. Replace fragment-only routes for indexable content. Check each refresh and distinct title, canonical and status. |
| Missing product returns a 200 shell | Prefer meaningful HTTP status. Where the app cannot return 404, G094–G095 describe navigating to an actual 404 URL or adding `noindex` for the error view. Check a valid product to avoid excluding the whole template. |
| JavaScript removes an initial `noindex` | Remove the unwanted directive from the original response. Google may skip rendering after seeing it ([G094 L257–258](sources/G094-understand-javascript-seo-basics.md)). If injecting a canonical, ensure there is only one and it agrees with the intended destination. |
| Missing below-fold items | Use viewport-based loading independent of user actions. Avoid deferring initially visible content. Verify media `src` and main text in rendered HTML. For infinite scroll provide stable paginated URLs and sequential anchors, and update history as a new chunk becomes primary. [G096 L7–44](sources/G096-fix-lazy-loaded-website-content.md), G154. |

**Architecture.** G097 treats dynamic rendering as a workaround. Prefer server-side or static rendering or hydration where appropriate. Comparable content across crawler and user versions matters. Serving substantially different material to manipulate rankings risks cloaking (G163).

## Configuration exceptions

- Responsive design uses the same URL and HTML. For dynamic serving inspect `Vary: User-Agent`. For separate mobile URLs check one-to-one mapping, matching statuses, access to both properties and device-appropriate redirects. Desktop points to itself as canonical and indicates the mobile alternate. Mobile points to the corresponding desktop canonical. Keep mobile hreflang relationships among mobile versions and desktop among desktop versions (G089).
- For AMP check equivalent content and actions, valid AMP markup, discoverability, pairing and matching structured data. Validate the AMP URL and inspect report errors (G090–G092). To retire just AMP, remove `rel="amphtml"` on the retained canonical and redirect the AMP URL to it using 301 or 302 per G093. Emptying the document can leave an older valid version served. For non-Google removal, both versions or CMS deletion, follow the separate G093 branch before committing.
- For a paywall compare the preview, subscriber content and authorized crawler treatment. For G163's paywall exception, verify Google sees the same full content as an entitled user and that flexible sampling guidance is followed. Review metering or lead-in and mark the paywalled section with appropriate structured data (G125). Do not send protected content to unauthorized clients merely hidden by JavaScript (G095). No publisher exception licenses an agent to cross a paywall.
