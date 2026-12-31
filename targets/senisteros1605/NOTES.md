# Dr Juan García de Ceniceros to his bishop, Alcalá, 23 December 1605 (NA 3.01.14 inv. 2442)

Status: read (key recovered from ciphertext-only; 1,267 of 1,271 cipher words, 99.7%; 23 October and 30 December 2026)

## Source

- Nationaal Archief, The Hague, 3.01.14 (Johan van Oldenbarnevelt), inv. 2442: "Missive van Don Juan Gara de Senisteros aan
  Juan de la Pena van 23 december 1605; afschrift (begin 17e eeuw)". 11 scans, 16 written pages, free through IIIF (`inv2442.json`).
- Spanish, clear and cipher mixed. Cipher on nine pages (1, 2 right, 4 left, 4 right, 5, 6, 7 left, 7 right, 10 right) and one word on
  scan 8. No decipherment on the sheets. How the letter came to Oldenbarnevelt is not known.
- Found by the Nationaal Archief sweep (`research/nationaal_archief/`, lead 13).

## Who solved it

- 23 October 2026, here: key from the first cipher line, pages 1-4 left copied, the rest read directly; about 97%.
- 30 December 2026, issue #5573, Jacob Houtrouw (writing as Jake Tschakka), with Claude, CC BY 4.0: a complete copy of all sixteen
  pages, the key found again on its own, a complete reading and translation, and the addressee. The files below are his.
- The two keys are the same.

## Writer and addressee

- Signed "D.or Ju.o Gar.a de Senizeros": García is the name, not "Gara".
- The addressee is a bishop: "obispo mi señor" stands at the foot of page 1 (seen on the scan). Juan de la Peña, the archive's
  addressee, is in the postscript only: he has passed through and is going to the court.
- The contributor concludes that it is Francisco Martínez de Cenicero, Bishop of the Canary Islands 1597-1607: the letter speaks of a
  visitation with many crossings, a letter from Tenerife, a man left in Madeira, and "the Regent", who gives up a canonry at Alcalá.
  The letter does not name him. The pages he cites (Catholic-Hierarchy, Álamo Martell 2016, Domínguez Ortiz 1964) were not
  opened by us; Catholic-Hierarchy refused our request.
- Our October text took de la Peña for the addressee and so said that Gara forged de la Peña's signature. It was the bishop's.

## Prior work

- Not in Haak & Veenendaal, *Bescheiden betreffende Johan van Oldenbarnevelt* (online OCR searched 23 Oct 2026). No web hit, not on
  DECODE. The contributor's web searches found no print either.

## The cipher

Five figures for the five vowels: 4=a, 8=e (open at the top), 3=i/y, 7=o, 2=u/v (`key.tsv`). Consonants in clear, word division kept,
no nulls, no code words. "2s.a" is vuestra señoría. Our October notes had also 5=s, 6=b/v and a looped sign for l or t (`{G}`):
on the scans these are the hand's own s, b, l and t.

## What was checked (30 December 2026, an AI agent)

- `decode.py`: the key gives the contributor's printed output in all 147 lines. `docs/_replay.py`: 1,271 words, one marked (tra[t]ado).
- All 120 keys against the 886 different words written in clear (ours, by script): 577 of 867 cipher words of three letters or more; next best 290.
- Scans 1, 4 right and 10 right (service.archief.nl, 1,800 pixels wide) read against `transcription.txt`: the cipher agrees.
- Not checked: the other scans, the English by a person who reads Spanish, the outside pages on the persons.

## Files

- `transcription.txt`, `key.tsv`, `decode.py` -> `decryption.txt`; `reading.md` (passages in cipher), `passages.tsv` (where they begin and
  end), `translation.md` (whole letter); `replay.py`, `replay.json`, `replay.tsv`.
- Older, kept as the first copy: `transcription_A.txt`, `decoded_A.txt`, `reading_B.md`, `key.md`. Where they differ, the new files stand.

## Transcription doubts

- Scan 7 left, line 8, "h4r34": r under a blot. read: haria. checked: image (contributor, full size), decode (haria); not seen by us.
- Scan 7 left, line 9, "q28" and "C7n 23n38ss8": written over. read: que conuiniesse. checked: image (contributor, full size), decode (que, conuiniesse); not seen by us.
- Scan 10 right, line 10, "tr4⬛4d7": t under a blot. read: tra[t]ado. checked: image (scan 10 right, seen by us), decode (tra[t]ado).

## Remaining gaps

- The four words above. Blocker: illegible (ink over the letter); the sense supplies them, so they are not counted.

## Escalation

- Key: complete. Retry: every cipher word has been read. Siblings: none known in 3.01.14.
