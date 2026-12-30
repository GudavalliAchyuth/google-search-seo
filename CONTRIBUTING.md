# Contributing

Issues and pull requests in English or German are welcome. A few lines of fictional HTML are often enough to reproduce a false positive.

## Report a problem

Tell us what the page is for, what you ran and what you expected. For a CSV issue, include the column names and two invented rows. Remove customer data, property URLs, queries and credentials. Report vulnerabilities [privately](SECURITY.md).

## Change a check

1. Fork the repository and create a branch from `main`.
2. Reproduce the problem in [validate_skill.py](skills/google-search-seo/scripts/validate_skill.py). Include a similar case that should still pass.
3. Make the smallest change that fixes the problem. For a documentation change, link the original Google page and note when you checked it.
4. Stage any new skill files before building. The ZIP includes only tracked paths under `skills/google-search-seo/` and uses their working copies.

Run these commands from the repository root with Python 3.9 or later. In PowerShell, use `python` instead of `python3`.

```sh
python3 tools/check_examples.py
python3 tools/package.py
```

The first command checks the [worked examples](examples/README.md). The second builds the ZIP in `dist/` and validates a freshly extracted copy. Keep generated files out of commits.

If you changed the optional browser inspector, run `node skills/google-search-seo/scripts/inspect_preview.cjs --self-test` with Playwright and Chromium installed. For a demo change, open [docs/index.html](docs/index.html) locally and test both languages and both reports.

Open a pull request against `main`. Include the result before and after the change, how to reproduce it and anything you could not verify.

## Sources and review

The handbook cites the Google archive by line number. Coordinate archive replacements in an issue so the source map, attribution, citations and tests stay in sync.

[Paul030508](https://github.com/Paul030508) created the project and reviews changes for release. Contributors retain copyright in their work and submit it under the [MIT license](LICENSE). Identify third-party material and its terms. Please follow the [community guidelines](CODE_OF_CONDUCT.md).
