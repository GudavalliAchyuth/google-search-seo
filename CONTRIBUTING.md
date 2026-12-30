# Contributing

English and German contributions are welcome. A small, reproducible example is often the most useful contribution.

## Start with one behavior

- **SEO practitioners** can report a false positive with a short, fictional HTML snippet and the intended page role.
- **Developers** can add a failing case and a control that should keep passing in `skills/google-search-seo/scripts/validate_skill.py`.
- **Writers** can improve a workflow with a specific request, a worked example and a direct link to the relevant official source.

Good first contributions include a minimal example of a multilingual page, a missing translation in a CSV header, or a clearer explanation of one warning. Search [existing issues](https://github.com/Paul030508/google-search-seo/issues) first.

## Submit a change

1. Fork the repository, create a branch and reproduce the behavior with fictional data. Keep client sites, exports, keys and credentials out of commits, screenshots and reports.
2. Keep the patch focused. Preserve the language of page copy and separate local observations from live results. For documentation changes, cite the official section and give the date you checked it.
3. Stage new skill files before packaging. The builder includes only tracked paths under `skills/google-search-seo/` and reads their working-tree contents.
4. Run both commands from a Git checkout using Python 3.9 or later.

```sh
python3 tools/check_examples.py
python3 tools/package.py
```

The second command builds a standalone ZIP and tests the extracted copy. The files under `dist/` stay local. If you change the browser helper and already have Playwright and Chromium installed, also run `node skills/google-search-seo/scripts/inspect_preview.cjs --self-test`.

5. Open a pull request against `main`. Include the observation, expected behavior, before/after result and checks run. Tell us which claims you could not verify.

## Source updates

The handbook cites archived files by line number. For a changed Google rule, open an issue or update the relevant handbook section with the official link. Coordinate archive replacements separately so the source map, attribution, citations and tests move together. Preserve license notices.

## Review and releases

[Paul030508](https://github.com/Paul030508) maintains this project and decides which changes are merged and released. Contributors retain copyright in their own work. Submit original contributions under the [MIT license](LICENSE). Identify any third-party material and its terms. Disclose security issues [privately](SECURITY.md).

## First contributions

Pick one of these small changes, check for existing work and say how you verified it.

| Idea | What would make it useful |
|---|---|
| A French Search Console sample | Confirm the real header names, then write two fictional rows and a test for an unknown header. |
| A multilingual release check | Supply two fictional pages with reciprocal language links and a broken version that changes only one URL. |
| A Windows quick start | Test the commands in PowerShell, including a checkout path with spaces. Include the Python version and expected output. |

The browser examples live in [docs/index.html](docs/index.html). Open the file directly. Toggle both page directives, retest, compare the two CSV scopes and switch languages. Keep the example offline and aligned with the Python output. Follow the [community guidelines](CODE_OF_CONDUCT.md).
