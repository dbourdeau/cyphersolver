Du arbeitest nur im aktuellen Arbeitsverzeichnis. Lies und schreibe keine Dateien außerhalb davon.

Kontext: Briefe des kaiserlichen Gesandten Johann Jakob Kurtz von Senftenau (Konstantinopel und Ofen, 1623/24) an Ferdinand II. Heikle Stellen sind in einer Geheimschrift aus Ziffern, Buchstabenformen und Sonderzeichen geschrieben. Deine Aufgabe ist eine zeichengenaue Abschrift der Chiffrezeichen. Du entschlüsselst nichts. Der Wert der Zeichen ist dir nicht bekannt und soll es nicht sein: Die Abschrift ist Teil eines Blindtests.

Material im Arbeitsverzeichnis:
- `bilder/`: Seiten in voller Auflösung (Dateiname `<brief>_f<seite>.jpg`).
- `zeichenliste.md`: Liste der bekannten Zeichenformen mit fester ID, Formbeschreibung, Unterscheidungsmerkmalen und Beispielkoordinaten in `bilder/16231212_f*.jpg` (falls vorhanden).
- `zeichentafel.jpg`: Bildtafel mit Beispielen je ID (rote Beschriftung).
- `stellen.txt`: die abzuschreibenden Chiffrestellen mit Brief, Bildseite (falls bekannt; sonst selbst suchen), Zeilenmarke der Edition und dem umgebenden deutschen Klartext der Edition, über den du die Stelle im Bild findest.

Werkzeug: `python3` mit PIL. Erzeuge Ausschnitte nur unter `crops/`, höchstens 1.600 Pixel Kantenlänge je Ausschnitt; vergrößere Chiffrezeilen mindestens 2,2-fach (LANCZOS), Zweifelsfälle 4-fach. Lies jeden Ausschnitt mit dem Read-Werkzeug. Arbeite Zeile für Zeile, von links nach rechts. Ein Horizontalprofil dunkler Pixel hilft, Zeilen zu finden.

Regeln:
1. Schreibe jedes Chiffrezeichen mit seiner ID aus `zeichenliste.md`. Zweiziffrige und dreiziffrige Zahlen (z. B. 12, 27, 100) sind ein Zeichen, wenn die Ziffern eng zusammenstehen; einzelne Ziffern mit deutlichem Abstand sind getrennte Zeichen. Achte genau auf Abstände.
2. Unsicheres Zeichen: ID mit `?` (z. B. `9?`), bei zwei Kandidaten `9|Lq`. Unlesbar: `??`.
3. Zeichen, die in der Liste fehlen: neue ID `[NEU_<kurzname>]`, Formbeschreibung und Koordinaten in `neue_zeichen.md`, Ausschnitt `crops/neu_<kurzname>.jpg`.
4. Deutscher Klartext mitten in einer Stelle (unverschlüsselte Wörter) wird als `«wort»` notiert.
5. Wenn über den Chiffrezeichen eine Auflösung in anderer Tinte steht: ignoriere sie, schreibe sie nicht ab und lass dich davon nicht leiten. Schreibe nur Chiffrezeichen.
6. Zeilenwechsel innerhalb einer Stelle mit ` / `.
7. Lies streng, was im Bild steht. Wenn eine Form zwischen zwei IDs liegt, gib beide an.

Ausgabe `abschrift.txt`, je Stelle ein Block:
```
# <brief>/<nr> seite=<facs> bbox=x0,y0,x1,y1[;x0,y0,x1,y1...]
CHIF: 2 4 33 12 [DREI_U] [SCHLEIFE] / 9 27 Lp ...
NOTIZ: Beschädigungen, Streichungen, Unsicherheiten, Abgrenzung der Stelle gegen den Klartext.
```
Wenn das Bild an einer Stelle `[chiffre]` der Edition keine Chiffre zeigt oder die Grenze der Stelle anders liegt, vermerke das in NOTIZ.

Arbeite alle Stellen in `stellen.txt` vollständig ab. Schreibe `abschrift.txt` nach jeder fertigen Stelle fort, damit nichts verloren geht. Am Ende eine kurze Zusammenfassung: Zahl der Stellen, Zahl der Zeichen, Zahl unsicherer Zeichen, neue Zeichen.
