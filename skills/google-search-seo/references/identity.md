# URL identity, variants and locales

## Classify the pair before changing signals · G033, G046, G086–G088, G107

1. Compare the rendered **main content**, purpose, language and user selection. Duplicate content alone is not a spam violation. Substantially translated content is different. Translated navigation around the same main text can still be duplicate.
2. If the old URL is retiring, use a direct permanent redirect to its equivalent. If both substantially similar versions must remain accessible, nominate a representative using `rel="canonical"`. For distinct pages such as successive list pages keep their own URLs. For real removals see [Site changes](changes.md).
3. Build a comparison for each URL of response chain, rendered main content, HTML and HTTP canonical, internal links, sitemap entry, hreflang, indexing rules and Google's selected canonical from URL Inspection. Record unavailable evidence. A **permanent** redirect or canonical annotation is a strong signal. Sitemap membership is weak. A temporary redirect can lead to processing the target without signaling that it should be canonical. Check other signals if the target appears. See [G087 L9–18](sources/G087-how-to-specify-a-canonical-with.md), [G087 L224–233](sources/G087-how-to-specify-a-canonical-with.md), [G078 L69–80](sources/G078-how-http-status-codes-affect-google.md) and [G107 L60–69](sources/G107-redirects-and-google-search.md). Google may select differently.
4. Align signals. Prefer an absolute self-reference on the preferred page and point equivalent copies to that address. Prefer one method. Use a valid HTML head or an HTTP Link header with an absolute URL, especially for non-HTML files. G087 limits support for the header to web search results. See [G087 L106–113](sources/G087-how-to-specify-a-canonical-with.md) and [G087 L158–209](sources/G087-how-to-specify-a-canonical-with.md). Avoid fragments and JavaScript changes to a source canonical. Keep language, media and other alternate annotations separate. G087 says canonical annotations carrying `hreflang`, `lang`, `media` or `type` are ignored for canonicalization.
5. Never use robots.txt, Removals or same-site `noindex` to force canonical choice. Link to the preferred URL and include it in the sitemap. Check HTTPS availability, certificates, redirects and contradictory HTTP references (G087).
6. If Google chose another host, examine templates or CMS plugins, wrong host responses, shared soft errors, unexpected redirects and injected annotations. Verify whether the destination is owned and inspect both when permitted. G088 recommends partners block indexing of syndicated content when duplication needs preventing. Do not prescribe cross-domain canonicals indiscriminately.
7. Retest the source and rendered annotations, inspect both URLs after recrawl and compare canonical reporting before declaring a traffic loss (G133).

Example HTML for the preferred page and its true duplicates

```html
<link rel="canonical" href="https://example.com/boots">
```

For a non-HTML duplicate, a response header can identify the preferred version

```http
Link: <https://example.com/guide.pdf>; rel="canonical"
```

## Classify list and product parameters · G046, G070, G096, G152–G154

| Example | Decision | Test |
|---|---|---|
| `/coat?color=green` | Give variants distinct stable paths or query URLs. For optional variant parameters G152 recommends the parameter-free product canonical. Keep the actual selection in research records. | Open the variant directly and verify the selected option and visible details. Do not apply this rule to every query string. |
| `/coats?page=2` | Give each page a distinct persistent URL and its own canonical. Link sequentially with anchors. A link back to the start is useful. Consistently include or omit `?page=1` for the first page. | Reload page two, verify different items and a crawlable next link. Shared titles and descriptions are acceptable for a paginated sequence. Google no longer uses head `rel="next"` or `rel="prev"` for this. |
| `/coats?order=price` | Decide whether the goal is to save crawling, prevent indexing or consolidate equivalent pages. Apply the corresponding control. | Confirm no useful product depends on the suppressed route. Keep `noindex` pages crawlable. |
| `/coats?size=m&color=red` | If a useful independent filter page, use consistent separators, fixed ordering for path filters and no duplicate filters. If crawling is unwanted, consider targeted robots rules or fragments for non-indexable UI state. Canonicals or nofollow may be less effective for controlling crawl volume. | Test valid filters against invalid, duplicate, empty and nonexistent pagination combinations. Return 404 at the invalid URL without redirecting everything to a common error. G070 gives an SPA caveat. |
| Session, tracking or relative time | Avoid volatile internal URLs and repeated parameter keys. Keep stable content addresses. | Compare internal, sitemap and canonical URLs. Preserve necessary attribution during redirects (G135). |

**Empty category versus empty filter.** [G152 L140–145](sources/G152-ecommerce-url-structure-best-practices.md) suggests crawlable `noindex` for a retained category with no items and considering 404 when the category is removed from browse and search. [G070 L75–81](sources/G070-managing-crawling-of-faceted-navigation-urls.md) directs empty or invalid filter combinations to return 404 on the requested URL. A temporarily unavailable individual product is a separate inventory decision (G111).

## International routing · G089, G155–G158

- **Multilingual** means different languages. **Multi-regional** means different target countries. Examine visible main text, currency, contact details, local links and actual audience. Google determines page language from visible content. HTML `lang` or `hreflang` alone cannot establish that the text is translated.
- Prefer distinct, directly accessible URLs with a visible way to switch. Avoid forced language redirects and IP-based variation as the only way to reach a locale. G158 says Googlebot commonly appears US-based and omits `Accept-Language`, while geo-distributed crawling also occurs. Test the default response. Treat Googlebot like other visitors from the same location and keep robots rules consistent.
- For same-language regional duplicates choose a preferred version and coordinate canonical and alternate annotations. Prefer a canonical in the same language or the best available substitute. Do not flatten genuinely translated versions into a single global canonical.
- Choose one maintainable method among head links, HTTP Link headers (including PDFs) or XML sitemap annotations. List fully qualified alternates, including self, on each version. Check reciprocal pairs. Missing returns can cause that pairing to be ignored. If a full mesh is impractical, prioritize bidirectional links to the originating language. Different domains are allowed. See [G157 L39–48](sources/G157-localized-versions-of-your-pages.md).
- Use ISO 639-1 language, optionally a supported ISO 3166-1 alpha-2 region. Check [G157 L231–264](sources/G157-localized-versions-of-your-pages.md) for script variants such as `zh-Hant`. Use `en-GB`, avoid `en-UK`, country alone and `es-419`. Consider a generic language catchall and `x-default` for unmatched users. Keep device-specific sets separate.

**Pair test.** On both English and French pages compare these same alternates, then independently check each page's own appropriate canonical. If a selector is listed, check its return links too.

```html
<link rel="alternate" hreflang="en" href="https://example.com/en/coat">
<link rel="alternate" hreflang="fr" href="https://example.com/fr/manteau">
<link rel="alternate" hreflang="x-default" href="https://example.com/choose">
```

Record missing return pairs, redirects to the wrong language, mismatched main text and non-indexable targets separately. Retest each affected locale after the fix.
