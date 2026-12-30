# Google Search SEO für Claude

Von [Paul030508](https://github.com/Paul030508) · [English](../README.md) · [Offline-Demo](https://github.com/Paul030508/google-search-seo/releases/latest/download/seo-demo.html)

Der Skill prüft HTML vor der Veröffentlichung und vergleicht Exporte aus der Google Search Console. Du kannst die Prüfskripte auch direkt mit Python ausführen.

Im [Beispiel](../examples/site/) tragen die Preisseite und die Vorschau dasselbe `noindex`. Du gibst vor, welche Seite in der Suche erscheinen soll. Der Prüfer meldet den Konflikt auf der Preisseite und lässt die Vorschau in Ruhe.

## Claude Code

Gib die Befehle einzeln in Claude Code ein.

```text
/plugin marketplace add Paul030508/google-search-seo
/plugin install google-search-seo@google-search-seo
```

Öffne eine neue Sitzung in deinem Projekt. Falls dein fertiges HTML in `dist/` liegt, probiere diese Anfrage aus.

> Prüfe dist/ vor der Veröffentlichung. Die Preisseite soll in der Google-Suche erscheinen, die Vorschau soll draußen bleiben. Zeig mir die Datei, die problematische Zeile und einen Nachtest. Ändere nichts.

## Claude.ai

[Lade google-search-seo.zip herunter](https://github.com/Paul030508/google-search-seo/releases/latest/download/google-search-seo.zip). Aktiviere die Codeausführung und [lade die ZIP als eigenen Skill hoch](https://support.claude.com/en/articles/12512180-use-skills-in-claude). Hänge eine HTML-Datei oder zwei vergleichbare Search-Console-Exporte an.

## Beispiele ohne Konto testen

Du brauchst Git und Python ab 3.9. [Zur Windows-Anleitung](../examples/README.md#windows)

```sh
git clone https://github.com/Paul030508/google-search-seo.git
cd google-search-seo
python3 tools/check_examples.py
```

Der Test arbeitet mit temporären Kopien. Er prüft unter anderem die [Sprachverweise zweier Seiten](../examples/hreflang/) und vergleicht [zwei CSV-Exporte](../examples/traffic/).

| Suchanfragen | Klicks vorher | Klicks nachher | Änderung |
| --- | ---: | ---: | ---: |
| Alle exportierten Zeilen | 100 | 15 | −85 |
| Nur „tea“, in beiden Dateien enthalten | 8 | 12 | +4 |

Für „coffee“ stehen in der ersten Datei 92 Klicks. Die Zeile fehlt im zweiten Export. Der spätere Wert ist unbekannt. Prüfe deshalb Zeitraum, Filter und Gesamtsumme im Bericht, bevor du auf einen Verlust für die gesamte Website schließt.

[Fehler melden](https://github.com/Paul030508/google-search-seo/issues/new?template=bug.yml) · [Mitmachen](../CONTRIBUTING.md) · [Google-Quellen](../skills/google-search-seo/references/attribution.md)
