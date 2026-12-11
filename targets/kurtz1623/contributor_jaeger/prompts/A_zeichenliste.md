Du arbeitest im Ordner des aktuellen Arbeitsverzeichnisses an einer historischen Chiffre. Kontext: Johann Jakob Kurtz von Senftenau, kaiserlicher Gesandter in Konstantinopel, schrieb am 12.12.1623 an Ferdinand II. Heikle Stellen sind in einer Geheimschrift geschrieben; in Wien wurde der Klartext in hellerer Tinte über die Chiffrezeichen geschrieben. Die Edition (ÖAW/QhoD) gibt diesen Klartext wieder. Eine Vorprobe ergab: homophone Buchstabenchiffre (je Buchstabe meist zwei Zeichen: Ziffern 2, 4, 5, 7, 9, 10, 12, 13, 14, 27, 30, 33, 45, 100, Buchstabenformen m, n, p, x, h, C, d-förmige Zeichen, Sonderzeichen wie Dreiecke, Quadrat, Kreis, Venus-, Gleich-, Kreuzzeichen), Blender (Nullzeichen) zwischen Wörtern, Schreibvarianten (etwa „gelt“ statt „geldt“).

Dateien:
- `bilder/16231212_f1.jpg` bis `_f8.jpg`: Seiten in voller Auflösung (rund 2.550 × 3.700 Pixel).
- `daten/block_1212_key.txt`: Stellen 1 bis 24 mit Seitenangabe, Kontext und zeitgenössischer Auflösung.
- `code/`: eigene Skripte dürfen nach `code/agent_A_*.py`.

Werkzeug: `python3` mit PIL ist vorhanden. Erzeuge Ausschnitte nur unter `crops/A/` (nicht über 1.600 Pixel Kantenlänge, damit beim Lesen nichts verkleinert wird) und vergrößere Chiffrezeilen mindestens zweifach (LANCZOS). Lies jeden Ausschnitt mit dem Read-Werkzeug. Arbeite Zeile für Zeile. Finde Stellen über Kontextwörter und die Zeilenstruktur (Horizontalprofil dunkler Pixel hilft, Zeilen zu finden).

Aufgabe 1: Zeichenliste. Lege `daten/zeichenliste.md` an: jede vorkommende Chiffrezeichenform mit kanonischer ID (Ziffern als Ziffern, z. B. `2`, `27`, `100`; Buchstabenformen als Kleinbuchstabe mit Präfix, z. B. `Lm`, `Lp`; Sonderzeichen als sprechende Großbuchstaben-ID in eckigen Klammern, z. B. `[DREI_O]`, `[DREI_U]`, `[QUAD]`, `[KREIS]`, `[VENUS]`, `[GLEICH]`, `[KREUZ]`, `[D]`). Je ID: genaue Formbeschreibung, Unterscheidung von ähnlichen Formen, Beispielstelle (Seite, Pixelkoordinaten), Klartextwert(e) laut Ausrichtung. Mehrziffrige Zahlen sind ein Zeichen, wenn sie eng zusammen geschrieben sind; achte auf Abstände.

Aufgabe 2: Abschrift und Ausrichtung der Stellen 1 bis 24 des Briefs vom 12.12.1623. Schreibe `daten/abschrift_1212_A.txt`, je Stelle ein Block:
```
# 1212/1 seite=facs_1 bbox=x0,y0,x1,y1 (eine Zeile je Chiffrezeile, falls mehrzeilig mehrere bbox)
KLAR: etwan darauß entstehen möcht,
CHIF: e:2 t:4 w:33 a:12 n:[D] | -:13 | d:9 a:27 ...
NOTIZ: ...
```
In `CHIF` steht jedes Chiffrezeichen in Schriftreihenfolge als `klartext:ID`. Für Blender `-:ID`. Für Zeichen, die eine ganze Silbe oder ein Wort bedeuten, `{silbe}:ID`. Wortgrenzen mit ` | `. Unsichere Lesung mit `?` an der ID (`t:4?`), unlesbares Zeichen als `?:??`. Wenn die Chiffre vom Klartext abweicht (fehlender Buchstabe, Zusatzbuchstabe, andere Schreibung), schreibe die Abweichung in NOTIZ; `KLAR` bleibt die Edition, die `CHIF`-Zeile folgt dem Bild. Interpunktion der Edition ohne Chiffre einfach weglassen.

Sei streng: Schreibe nur, was du im vergrößerten Bild siehst, nicht was der Schlüssel erwarten lässt. Wenn ein Zeichen mit der erwarteten Belegung nicht übereinstimmt, notiere das gesehene Zeichen. Die Abschrift dient später als Grundlage für einen Blindtest, daher zählt Genauigkeit vor Vollständigkeit.

Aufgabe 3: Am Ende `daten/schluessel_A.tsv` (Spalten: ID, Klartextwerte mit Häufigkeit, Zahl der Belege) aus deiner Abschrift per Skript erzeugen und kurz in `daten/bericht_A.md` festhalten: Systemtyp, Zahl der Zeichen, Homophonie je Buchstabe, Blender, Silben-/Wortzeichen, Auffälligkeiten.

Arbeite gründlich und vollständig für alle 24 Stellen. Antworte am Ende mit einer kurzen Zusammenfassung.
