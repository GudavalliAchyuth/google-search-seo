# Changelog

## 8.2.2

First public release from this repository. The Claude Code plugin and the standalone Claude.ai ZIP share one skill folder.

- Treat embedded JSON and import maps as data when checking for empty JavaScript pages. A fallback heading inside `noscript` no longer hides an otherwise empty app.
- Avoid false missing-price and missing-rating warnings on typed JSON-LD references. Detect empty offer objects and incorrectly formatted currency codes.
- Distinguish invalid date strings from expired offers and recognize older `.htm` entry pages.
- Preserve the original source archive. Add offline examples, package verification and 12 regression cases for 200 offline cases in total.

## 8.2.1

The pre-publication version added page creation and live review workflows, product and event checks, a source attribution index and a Claude Code marketplace manifest.
