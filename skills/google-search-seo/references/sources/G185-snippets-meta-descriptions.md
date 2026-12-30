# Control Your Snippets in Search Results (Supplemental Summary)

> Supplemental Google Search Central summary added alongside the original clipping archive (reference: [Google Search Central](https://developers.google.com/search/docs/appearance/snippet)). Pair with `controls.md` (`G100`) for snippet restriction directives.

## How Google creates snippets

Snippets are automatically generated to match each specific user query. Google pulls primarily from visible main page content and uses `<meta name="description">` when it gives users a clearer summary than an excerpt from the body alone.

## Best practices for `<meta name="description">`

1. **Prefer specific summaries for distinct pages. Paginated sequences can share a description (G154).** Avoid reusing a single sitewide boilerplate sentence across all URLs.
2. **Summarize the concrete page content and facts.** Include helpful, scannable details users care about (e.g., scope, pricing range, location, publication date, author, or supported platforms) rather than generic marketing fluff.
3. **Write natural, coherent copy.** Avoid lists of raw keywords. There is no fixed character count limit; Google truncates snippets dynamically based on device width.
4. **Match visible page reality.** Do not promise features, prices, or free offers in the meta description that contradict the visible page.

## Snippet controls

- `nosnippet`: Prevents text snippets and video previews, and restricts direct text input to AI Overviews / AI Mode (`G100`).
- `max-snippet:N`: Sets a maximum character length (`0` equals `nosnippet`; `-1` sets no limit).
- `data-nosnippet`: HTML boolean attribute on `<span>`, `<div>`, or `<section>` to exclude specific page passages from snippets (do not rely on JavaScript toggling after load).
- Note: Updating `<meta name="description">` never forces Google to display it verbatim; verify actual display after recrawl.
