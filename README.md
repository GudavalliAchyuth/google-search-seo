# Google Search SEO for Claude

By [Paul030508](https://github.com/Paul030508) · [Deutsch](docs/README.de.md) · [Releases](https://github.com/Paul030508/google-search-seo/releases) · [Offline demo](https://github.com/Paul030508/google-search-seo/releases/latest/download/seo-demo.html)

A Claude skill for reviewing a site before release and investigating changes in Google Search traffic. The Python checks also run on their own.

Say your build contains two pages with `noindex`. The pricing page needs to show up in search. The preview should stay out. Here’s what the [sample audit](examples/site/) reports.

| File | Finding | Action |
| --- | --- | --- |
| [pricing/index.html](examples/site/pricing/index.html) | `PUBLIC_NOINDEX` | Remove the tag and retest. |
| [preview/index.html](examples/site/preview/index.html) | `EXPECTED_NOINDEX` | Leave the tag in place. |

The distinction comes from the goal you give the checker. The HTML alone can’t tell you whether Google has indexed a page.

## Install

### Claude Code

Run these commands one at a time in Claude Code.

```text
/plugin marketplace add Paul030508/google-search-seo
/plugin install google-search-seo@google-search-seo
```

Open a new session in your project. For a build in `dist/`, try this request.

> Check dist/ before release. Pricing should be searchable and the preview should stay out of search. Show me the file, the conflicting line and how to verify the fix. Leave the files unchanged.

### Claude.ai

[Download google-search-seo.zip](https://github.com/Paul030508/google-search-seo/releases/latest/download/google-search-seo.zip) and [upload it as a custom skill](https://support.claude.com/en/articles/12512180-use-skills-in-claude) with code execution enabled. Attach an HTML file or a pair of Search Console exports. GitHub’s “Source code” download contains the whole repository.

## Try it without an account

Use Git and Python 3.9 or later. [Windows instructions](examples/README.md#windows)

```sh
git clone https://github.com/Paul030508/google-search-seo.git
cd google-search-seo
python3 tools/check_examples.py
```

The runner uses temporary copies. It checks the pricing page, breaks and restores a language link, then compares query exports. All three checks run offline with the Python standard library.

- [Missing hreflang link](examples/README.md#a-missing-hreflang-return-link) · Why the warning appears on the German page when the fix belongs in the English file.
- [Search Console comparison](examples/README.md#french-query-exports) · How an export can lose 85 clicks while its only shared query gains four.

## Sources and contributions

The skill includes a [snapshot of 170 Google documents](skills/google-search-seo/references/attribution.md) from December 2026. Each entry links to its original page. Check the original for recent changes.

[Report a false positive](https://github.com/Paul030508/google-search-seo/issues/new?template=bug.yml) with a small fictional example, or [send a patch](CONTRIBUTING.md). Please keep client data private.

[MIT license](LICENSE) for the original code and text. [Separate terms](skills/google-search-seo/references/attribution.md) apply to the archived Google material. This project is independent of Google and Anthropic.
