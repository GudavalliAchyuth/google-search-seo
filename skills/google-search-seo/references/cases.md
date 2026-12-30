# Worked cases and recovery

Use a case only when it matches the decision. Numbers and paths below are illustrative. Follow the requested output format.

## A public page is missing

**Question.** “Bei Google fehlt /angebote/. Im Browser ist alles da.”

**Evidence.** A captured initial response carries noindex. The rendered page removes it. No URL Inspection data is available.

**Answer.** “Die erste HTML-Antwort für /angebote/ enthält noindex. Google kann das Rendern deshalb überspringen, bevor JavaScript die Anweisung entfernt. Für eine öffentliche Seite würde ich die Anweisung im Ausgangstemplate entfernen und zusätzlich die HTTP-Header prüfen. Ob die URL aktuell indexiert ist, bleibt ohne den gespeicherten Prüfbericht offen.”

Verify the [G094 passage](sources/G094-understand-javascript-seo-basics.md) on robots meta tags. If only a screenshot is available, state what it shows. Do not invent the initial response. If the user names only “Suche”, establish whether the failing result is on Google or the website's internal search.

## Release decision with intentional exclusions

**Question.** “Die englische Produktseite soll live, unsere Vorschau aber nicht. Welche Warnungen zählen?”

**Evidence.** A sitemap lists the product URL. Its canonical points to the intentionally excluded preview. The static checker reports both issues plus noindex on the preview.

**Answer.** “Vor der Freigabe würde ich das Canonical der Produktseite auf die bestätigte öffentliche Adresse ändern. Das löst beide widersprüchlichen Signale. Die Vorschau behält noindex. Bei vertraulichen Inhalten braucht sie zusätzlich Zugriffsschutz.”

After an authorized fix, check the regenerated product, sitemap and an unchanged preview. Report only the local outcome until the live response and selected canonical can be checked. See [URL identity](identity.md) and [controls](controls.md).

## Changing export coverage

**Question.** “Die Klicks sind gefallen. Liegt es an meinen neuen Titeln?”

**Evidence.** Total clicks across the provided rows declined. On shared pages impressions fell while the click rate rose. A previously prominent URL has no row in the later export.

**Answer.** “In den vergleichbaren Zeilen gab es weniger Einblendungen und eine höhere Klickrate. Das belegt keine Verschlechterung durch die Titel. Prüfe zuerst, ob die fehlende URL umgezogen ist oder der Export die Zeile abschneidet. Vergleiche die Berichtssummen unter denselben Filtern.”

State actual numbers and period labels when available. For ranking or demand hypotheses compare the affected segment to an unchanged one. See [measurement](measurement.md).

## When a tool cannot finish

| Symptom | Next useful action |
|---|---|
| A package path cannot be found | Resolve the script relative to the installed skill. Pass the website or export as an absolute input. Never run a similarly named file from the audited site. |
| ZIP contains drafts and a build | Inspect filenames. Select the confirmed deployed directory with `--zip-root` in the [local audit](local-audit.md). Preserve any locale or deployment prefix. If the mapping is unclear, give file-level findings and defer cross-page claims. |
| No Python or no HTML build | Read representative templates, routing and response samples. Label sample size and unresolved runtime facts. |
| Missing browser dependency or unreachable local preview | Use an existing permitted render, static artifacts or captured headers. Report which views were available. Do not install dependencies or start unfamiliar code just to complete a read-only audit. |
| Several plausible tables or no matching keys | Verify the requested dimension, encoding, filters and migrations. If the choice affects the outcome and remains unresolved, ask for that choice only. |
| An archive, API or live report is unavailable | Finish supported work. Identify the exact missing source and what decision it would change. For an uncertain write, check durable state before acting again. |
