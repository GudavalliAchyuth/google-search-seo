# Google Search SEO for Claude

**Catch indexing mistakes before launch and investigate changes in Search Console clicks.** Run the skill in Claude Code or Claude.ai. The Python examples work offline without an account or API key.

[Download the Claude.ai ZIP](https://github.com/Paul030508/google-search-seo/releases/latest/download/google-search-seo.zip) · [Deutsch](docs/README.de.md) · [Run locally](#try-it-without-an-account) · [Contribute](CONTRIBUTING.md)

[![Validate skill](https://github.com/Paul030508/google-search-seo/actions/workflows/validate.yml/badge.svg)](https://github.com/Paul030508/google-search-seo/actions/workflows/validate.yml)
[![Latest release](https://img.shields.io/github/v/release/Paul030508/google-search-seo?color=226054)](https://github.com/Paul030508/google-search-seo/releases/latest)

![Example release review. The pricing page needs to be found. The preview should stay excluded. Both carry noindex.](docs/preview.png)

## Install

| Where you work | Start here |
|---|---|
| A site repository | [Install in Claude Code](#claude-code) to inspect a build in context. |
| A chat with files | [Upload the skill ZIP](#claudeai) and attach HTML or two CSVs. |
| A local terminal | [Try the Python examples](#try-it-without-an-account) with fictional data. |

### Claude Code

In an interactive session, run these commands in order.

```text
/plugin marketplace add Paul030508/google-search-seo
/plugin install google-search-seo@google-search-seo
```

Open a new session and try this prompt in your site project.

> Check the built HTML in dist/ before launch. The pricing page should appear in Google. The preview should stay out. Give me the most important blocker, the file that proves it and a retest. Read only.

### Claude.ai

Download [google-search-seo.zip](https://github.com/Paul030508/google-search-seo/releases/latest/download/google-search-seo.zip) from the release assets. Use Claude's [custom skill upload](https://support.claude.com/en/articles/12512180-use-skills-in-claude) with code execution enabled. The release asset contains the standalone skill folder. GitHub’s automatic source archive contains the full repository.

Attach an HTML file or two comparable Search Console CSVs. If your interface cannot attach a website ZIP, use the local checker below.

## Try it without an account

These examples use Python 3.9+ and the standard library. The two checkers run offline. They work without Claude, a Google account or an API key.

```sh
git clone https://github.com/Paul030508/google-search-seo.git
cd google-search-seo
python3 skills/google-search-seo/scripts/seo_audit.py examples/site \
  --base-url https://example.com/ \
  --expect-indexable pricing/index.html \
  --expect-noindex preview/index.html
```

The example intentionally exits with code **1**. Open the two files to see why.

| File | Result | Decision |
|---|---|---|
| [pricing/index.html](examples/site/pricing/index.html) | `PUBLIC_NOINDEX` | Remove the conflicting directive on the page meant for search. |
| [preview/index.html](examples/site/preview/index.html) | `EXPECTED_NOINDEX` | Preserve the intended exclusion. Use access controls for private content. |

Run `python3 tools/check_examples.py` to see the corrected build pass. It works on a temporary copy and checks that the preview remains excluded.

### Did clicks really drop?

```sh
python3 skills/google-search-seo/scripts/gsc_compare.py \
  examples/traffic/before.csv examples/traffic/after.csv
```

| Scope | Before | After | Change |
|---|---:|---:|---:|
| All exported queries | 100 | 15 | −85 clicks |
| Only the query present in both files | 8 | 12 | +4 clicks |

The query with 92 clicks in the first export is missing from the second. Its later click count is unknown. Check the report totals and filters before drawing a site-wide conclusion. [Inspect the two sample files](examples/traffic/).

## What else can I ask?

| Task | Example |
|---|---|
| [Debug a missing page](skills/google-search-seo/references/live-page.md) | “The page opens in a browser. What evidence would tell me why Google can't find it?” |
| [Review a migration](skills/google-search-seo/references/changes.md) | “Check the old-to-new URL mapping, canonical targets and language variants.” |
| [Review structured data](skills/google-search-seo/references/features.md) | “Compare the visible offer with the JSON-LD. Flag missing facts instead of guessing.” |
| [Improve page copy](skills/google-search-seo/references/improve.md) | “Schreib mir einen Titel und eine Beschreibung mit den belegten Produktdaten.” |
| [Compare a mobile render](skills/google-search-seo/references/evidence-tools.md) | “Does the product content exist before JavaScript runs?” The optional local preview uses Node.js, Playwright and Chromium. |

## Evidence and limits

The [skill](skills/google-search-seo/SKILL.md) links to 170 archived Google documents and three editorial notes. The [source map](skills/google-search-seo/references/index.md) and [original URLs](skills/google-search-seo/references/attribution.md) let you check the evidence. The archive is a December 2026 snapshot. Check the current official page for changing features.

A static HTML check cannot prove the live HTTP status, Google's chosen canonical, indexing, display or ranking. The skill does not automate Google Search queries. Live page checks and documentation updates need network access. The local Python scripts can be run on your own machine without submitting your data to an AI service.

## Help improve the checks

**Have a false positive?** [Report a minimal example](https://github.com/Paul030508/google-search-seo/issues/new?template=bug.yml). A few lines of fictional HTML plus the expected result are enough. Please keep client data, access tokens and real exports private.

[First contributions](CONTRIBUTING.md#first-contributions) · [Community guidelines](CODE_OF_CONDUCT.md) · [Security](SECURITY.md) · [Release history](CHANGELOG.md)

Created and maintained by [Paul030508](https://github.com/Paul030508). Original project code and text are available under the [MIT license](LICENSE). Archived Google text and its code samples have [separate attribution and license terms](skills/google-search-seo/references/attribution.md). This independent project is unaffiliated with Google and Anthropic.
