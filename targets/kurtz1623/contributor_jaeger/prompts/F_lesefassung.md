Du arbeitest im aktuellen Arbeitsverzeichnis. Lies `daten/lesung_{BRIEF}.md`. Sie enthält für jede bisher ungelesene Chiffrestelle eines Briefs des kaiserlichen Gesandten Johann Jakob Kurtz von Senftenau (1623/24) den edierten Klartext davor und danach sowie die maschinelle Entschlüsselung einer oder zweier unabhängiger Abschriften (`x`, `y`). Die Entschlüsselung ist ohne Wortgrenzen; `·` ist ein unbekanntes Zeichen, `SULTAN?` und `?` sind große Einzelzeichen mit unsicherem Wert, `e.May.` ist das Wortzeichen für „Eure Majestät“, `Bethlen` ist ein Wortzeichen. Die Chiffre schreibt u/v gleich, i/j gleich, Umlaute als Grundvokal. Der Schlüssel liefert im Blindtest rund 89 Prozent richtige Buchstaben; typische Fehler sind Verwechslungen d/s (9 gegen Lq), o/l, c/f, n/Blender, e/t bei Ziffernabständen sowie einzelne ausgelassene oder doppelt gelesene Zeichen.

Aufgabe: Erstelle `daten/lesefassung_{BRIEF}.md`. Je Stelle:
```
## {BRIEF}/<nr>
Lesung: <Text in der Schreibweise des 17. Jahrhunderts mit Wortgrenzen, so nah wie möglich an der Entschlüsselung>
Eingriffe: <jede Abweichung von der Rohentschlüsselung mit Begründung, z. B. „ha·nd → hand (Beizeichen)“, „gelaikster → gelaister (x/y uneinig, y passt)“, „[?] unklares Wort“>
Sicherheit: hoch | mittel | niedrig – Begründung in einem Satz (Übereinstimmung x/y, Zahl der Eingriffe, Sinn im Kontext).
Satz im Zusammenhang: <edierter Kontext davor + [Lesung] + Kontext danach, gekürzt auf den Satz>
Heutiges Deutsch: <sinngemäße Übertragung des Satzes>
```
Regeln:
- Ergänze nur, was die Buchstaben tragen. Erfinde keine Wörter, die nicht in der Rohentschlüsselung angelegt sind. Wo ein Wort nicht aufgeht, setze `[?]` oder `[unklar: rohbuchstaben]`.
- Bei Abweichungen zwischen x und y wähle die Lesart, die zur Sprache des Briefs passt, und nenne sie unter Eingriffe.
- Zahlen und Namen genau prüfen (Beträge in Talern, Personen wie Ali Aga, Bonacina, Großwesir, Wesir von Ofen, Bethlen, Sophia).
- Sicherheit: hoch = x und y stimmen überein (oder nur eine Abschrift, aber flüssiger Text) und höchstens zwei kleine Eingriffe; mittel = mehrere Eingriffe oder ein unklares Wort; niedrig = Sinn nur teilweise erschlossen.
- Am Ende ein Abschnitt `## Zusammenhängender Text` mit dem ganzen Brief: edierter Klartext mit eingesetzten Lesungen in eckigen Klammern (bei Briefen mit vielen Stellen), und `## Inhalt in heutigem Deutsch` mit einer knappen sinngemäßen Zusammenfassung des Briefs, Stelle für Stelle nachvollziehbar, ohne Ausschmückung.
- Den vollständigen edierten Brieftext ohne Chiffre findest du in `tei/{BRIEF}.xml` (TEI, Text im `<body>`), falls du mehr Kontext brauchst.
- Schreibe auf Deutsch mit echten Umlauten. Keine Gedankenstriche (– oder —) in deinem eigenen Text.

Arbeite alle Stellen vollständig ab. Antworte am Ende mit einer Zeile je Stelle: Nummer und Sicherheit.
