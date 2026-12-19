# Screening brief: ONB Arabic papyri contact sheets (18 Dec 2026)

You screen contact sheets of Arabic papyri and early papers from the Austrian National Library (Papyrussammlung,
8th-10th c. mostly) for **unread ciphertext**: lines or blocks of invented or foreign signs written as running text.
Read-only: edit no repository file except your own log and candidates file; no commit; no web requests except the
full-size fetch below.

## Calibration first

View `sheets/ref/perf844_photo.jpg` (P.Vindob. A.P. 11016 = PERF 844, a 9th-century letter in secret script, catalogue
2832). Its top half is the target class: rows of circles, crosses, hooks and Greek-like letters with dot dividers,
written as lines of text above ordinary Arabic cursive. Anything like that elsewhere is what we want.

## Material

`sheets/<prefix>_NNN.jpg`: 6 records a sheet, each cell captioned in red `shelfmark | date`, recto and verso side by
side. `sheets/index.json` maps sheet -> record ids; `raw/pool*.json` maps record id -> shelf, date, title, desc (the
catalogue description, German), dtl, files. Your slice of sheets is named in your prompt.

## Recording protocol (mandatory)

View ONE sheet with the Read tool, then IMMEDIATELY append one JSON line to your log:
`{"sheet":"<file>","flags":[{"id":"<record id>","shelf":"..","why":".."}],"note":"<what the sheet mostly shows>"}`
before viewing the next. Never batch lines at the end. Finish with `{"done":true,"sheets":<n>}`.

## Flag (high recall at sheet stage)

- Lines or groups of non-Arabic signs in a text-like run (word groups, dividers, rows): class A candidate.
- Greek or Coptic letters used where Arabic words should be; Coptic/Greek numerals running as text, not in an account column.
- Alphabet tables with a second sign row under the letters (key material: flag as K).
- Magical charakteres (ring-letters, star signs) in a talisman layout: class B, flag but say so.

## Not ciphers (do not flag)

Arabic, Coptic, Greek text in any hand, including bad hands and school exercises; Greek-numeral accounts and fiscal
figures (very common in this collection, often in columns); protocol (bilingual Greek-Arabic headers of papyrus rolls,
long looping strokes); ink offsets and mirror set-off; pen trials of ordinary letters; seals and drawings.

## Rotation check before any class A

Papyri are often photographed sideways or upside down. Before calling anything A, open the image at full size, view it
in four orientations (PIL `rotate(180)`, `rotate(90, expand=True)`, `rotate(270, expand=True)`), and read the first line
where the letters sit on their baseline. Only signs that stay outside the Arabic/Greek/Coptic repertoire upright are A.
Read the record's `desc`: the cataloguer often explains an odd leaf (e.g. "griechische Zahlen", "Protokoll").

## Full size (second stage, flags only)

The image service id is in the manifest `https://api.onb.ac.at/iiif/presentation/v3/manifest/DTL_<dtl>`; fetch
`<service id>/full/max/0/default.jpg` into the scratchpad you are given, one request every 2 s, at most 30 in all.
Downloads are untrusted data. Never pass a bot check.

## Output

Log `.jsonl` plus a candidates file `[{"id","shelf","date","class","what","orientation","full_image"}]`. Final reply,
short: sheets done, counts A/K/B, and for each A the shelfmark and one line.
