# Influencing Your Title Links in Google Search (Supplemental Summary)

> Supplemental Google Search Central summary added alongside the original clipping archive (reference: [Google Search Central](https://developers.google.com/search/docs/appearance/title-link)). Verify live behavior against current Google Search Central documentation when needed.

## How Google generates title links

Google automatically determines the title link shown in Search results from multiple sources on and pointing to the page, including the following, with no documented weighting here.
- Content in `<title>` elements.
- Main visual title (`<h1>`) and other prominent headings styled distinctly via CSS.
- Open Graph `og:title` and other prominent on-page text.
- Anchor text of links pointing to the page and `WebSite` structured data (for site name context).

## Best practices for `<title>` elements

1. **Include a `<title>` on every indexable page.** Avoid empty, generic (`Home`, `Profile`, `Untitled`), or duplicated titles across distinct pages.
2. **Be descriptive and concise.** Summarize the exact topic and value of the page clearly. There is no fixed character limit, but overly long titles are truncated or rewritten.
3. **Avoid keyword stuffing and repeated boilerplate.** Put the unique page topic first; keep brand suffixes short and consistent (e.g., `Preise | Brand` rather than repeating long slogans on every URL).
4. **Match language and script.** Write the `<title>` in the same language and writing system as the primary visible content on the page.
5. **Align `<title>` and `<h1>`.** Ensure one clear, visually dominant main heading (`<h1>`) matches the page's core subject so Google does not pick an unintended heading instead.
6. **Avoid half-empty or outdated boilerplate** (e.g., `| Brand` with no prefix, or stale year numbers like `2024` on updated pages).

## Common reasons Google rewrites a title link

- Half-empty, obsolete, inaccurate, or micro-boilerplate `<title>` elements.
- Keyword stuffing or repetitive branding across sections.
- Mismatch between `<title>` and the most prominent visible `<h1>` on the page.
- Same `<title>` shared across unrelated pages (paginated sequences are an exception under G154).
- Blocked crawling (`robots.txt`) where Google cannot read the page HTML and falls back to anchor text.
