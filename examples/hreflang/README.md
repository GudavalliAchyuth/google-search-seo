# Find a missing hreflang return link

Both walking route pages list themselves and the other language. From
the repository root, run the local audit with the same origin as the links.

```sh
python3 skills/google-search-seo/scripts/seo_audit.py examples/hreflang --base-url https://example.com/
```

The report should show `alternate URL matches in local HTML: 4/4` and
no hreflang warnings. Each page supplies two links.

## Break the pair

Remove this single line from [the English page](en/index.html).

```html
  <link rel="alternate" hreflang="de" href="https://example.com/de/">
```

Run the same command again. Look for `WARN de/index.html [HREFLANG_RETURN]`.
The warning appears on the **German** page because it points to the English
page and the English page no longer links back. The audit still exits with
code 0 for this warning, so check the report text.

Restore the line inside the English page's `<head>` and rerun the audit.
The warning disappears and all four links match again.

See [Google's guidance on localized versions](https://developers.google.com/search/docs/specialty/international/localized-versions).
