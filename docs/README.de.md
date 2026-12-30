# Google Search SEO für Claude

Prüfe vor einem Relaunch, ob wichtige Seiten aus Versehen aus der Suche ausgeschlossen sind. Vergleiche Search-Console-Exporte und prüfe, ob sich die sichtbaren Zeilen überhaupt für einen Vergleich eignen.

[Englische Projektseite](../README.md) · [ZIP für Claude.ai](https://github.com/Paul030508/google-search-seo/releases/latest/download/google-search-seo.zip) · [Mitmachen](../CONTRIBUTING.md)

## Claude Code

Gib die folgenden Befehle nacheinander in einer Claude-Code-Sitzung ein.

```text
/plugin marketplace add Paul030508/google-search-seo
/plugin install google-search-seo@google-search-seo
```

Öffne eine neue Sitzung im Projekt. Eine erste Anfrage könnte so aussehen.

> Prüfe den fertigen Website-Ordner dist/ vor der Veröffentlichung. Die Preisseite soll in Google erscheinen, die Vorschau soll draußen bleiben. Nenne mir den wichtigsten Befund mit Dateipfad und Nachtest. Ändere nichts.

## Claude.ai

Lade die [fertige Skill-ZIP](https://github.com/Paul030508/google-search-seo/releases/latest/download/google-search-seo.zip) unter den benutzerdefinierten Skills hoch. Aktiviere die Codeausführung. Das automatisch erzeugte GitHub-Quellarchiv enthält zusätzlich die Entwicklungsdateien. [Anleitung von Anthropic](https://support.claude.com/en/articles/12512180-use-skills-in-claude)

## Beispiele lokal testen

Python ab 3.9 genügt. Die Beispielprüfung benötigt weder einen Account noch eine Internetverbindung nach dem Klonen.

```sh
git clone https://github.com/Paul030508/google-search-seo.git
cd google-search-seo
python3 tools/check_examples.py
```

Der erste Test prüft zwei Seiten mit identischem `noindex`. Auf der Preisseite widerspricht das dem Ziel, auf der Vorschau ist es beabsichtigt. Der zweite Test zeigt, warum 85 Klicks weniger in den exportierten Zeilen und vier Klicks mehr bei der gemeinsamen Suchanfrage gleichzeitig stimmen können.

Die [Einzelbefehle](../README.md#try-it-without-an-account) zeigen die vollständigen Ausgaben. Die HTML-Prüfung kann keine Aussage über den tatsächlichen Indexstatus treffen. Die [Quellenübersicht](../skills/google-search-seo/references/attribution.md) verlinkt auf die aktuellen Originalseiten.

| Ausgewertete Suchanfragen | Vorher | Nachher | Änderung |
|---|---:|---:|---:|
| Alle exportierten Zeilen | 100 | 15 | −85 |
| Nur „tea“, in beiden Dateien enthalten | 8 | 12 | +4 |

Für „coffee“ stehen in der ersten Datei 92 Klicks. Die Zeile fehlt im zweiten Export. Der spätere Wert ist unbekannt. Prüfe deshalb Zeitraum, Filter und Gesamtsumme im Bericht, bevor du auf einen Verlust für die gesamte Website schließt.

## Etwas entdeckt?

Meldungen auf Deutsch und Englisch sind willkommen. Ein kleines erfundenes Beispiel genügt. Bitte keine Kundendaten, Zugangsdaten oder echten Exporte veröffentlichen. [Fehler melden](https://github.com/Paul030508/google-search-seo/issues/new?template=bug.yml)
