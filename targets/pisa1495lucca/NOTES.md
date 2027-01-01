# pisa1495lucca: letter from Lucca to the lords of Pisa, 28 August 1495, key B3

Status: no write-up (record in results.json only: deciphered at the time) · read in part · 12 of 16 cipher words (75.0%), with the decipherment the recipient's clerk wrote over the cipher.
A text of fewer than 40 cipher words is "read" with at most 2 holes (README Conventions); this one has 4, so the floor
does not apply. Counted by `count.py`.

Class since 1 Jan 2027: **read (at least 75% of the cipher words)**, by the thresholds of README Conventions; the counts are unchanged. Lines that cite the 95% bar are older.

**Who read it before us.** The Anziani's clerk at Pisa deciphered this letter on arrival; his decipherment is written
letter by letter over the cipher. The readings are his. What is new here: the transcription, the key rebuilt from his
glosses (`key.tsv`), a check of his glosses against it, and the English. No edition was found. Not an independent
solution.

Sibling folders from the same DECODE record, in other keys: `targets/leoli1495` (the key of f. 243) and `targets/pisa1495`
(key A, the envoys' key of 1495-96, and key B1, the first part of the letter of 1 March 1496). With this letter's key B3
the record holds four keys.

## The letter

Archivio di Stato di Pisa, Comune di Pisa, letters to the Anziani, f. 257; DECODE record R1924, photograph 10
(<https://de-crypt.org/decrypt-web/RecordsView/1924>; images not included, the archive's permission is needed to publish
them). Thirteen lines of clear Italian with sixteen cipher words in lines 2-7, dated "Ex Luca 28 Augusti 1495", signed
"Servitor Pet(ru)s d'Ar?iano" (the fourth letter of the surname is not sure; d'Arciano is likely but not settled).

## How the cipher works

A substitution of signs for letters, with digit pairs written close together as single signs (the clerk writes one
letter over each pair), a few homophones and signs for doubled letters: m = a, 13 = i, 30 = o, ℊ = e, 14 = r, Ɛ = t,
B = s, 20 and 6 = n, 15 = u, β = f, 10 = d, 0 and 24 = l, 4 and t = c, K = z, oH = p; ʒ is never glossed (g only from the
word fit, so key.tsv gives it no value), ₤ = ll, ℊ‡ = rr, (C = tt; one code sign, Θ— glossed "Com°". The sign shapes are of the same family as key B1
of the 1496 letter (`targets/pisa1495`, `key_B1.tsv`), but every shared shape has another value.

A worked line, L04:

    4 30 20 Ɛ 14 m B ℊ ʒ 20 13 | t 13 Ɛ m 10 ℊ ₤ m | oH 13 B m
    c o  n  t r  a s e g n  i  | c i  t a d  e ll a | p  i  s a     "contrasegni [della] citadella di Pisa"

## What was happening

In the Treaty of Turin (August 1495) Charles VIII undertook to restore Pisa and its fortresses, and Livorno, to Florence
(Guicciardini, *Storia d'Italia*, book II). This letter, written in Lucca on 28 August 1495, warns the Anziani that "the countersigns of the citadel of Pisa and of its fortress,
likewise of the towers and fortresses of Livorno" have been handed over, and that Pisa must keep strict guard. That the
countersigns are those the French garrisons were to give up under the treaty is our inference from the date and the
content.

## How it was read and counted

The cipher and the clerk's glosses were transcribed sign by sign from crops of the photograph by an AI agent; the key
was built from the 92 glossed units. An agent that had not built it compared 40 random units with the image: 39 agree,
1 doubtful. `count.py` reads a word when the clerk's gloss is legible, or when the key gives every sign and the word is
accepted in `judgements.tsv`. Read: 6 words where key and gloss agree, 6 where the gloss is faint and the key's word is
accepted. Holes (4): the code sign glossed "Com°" (expansion not settled: come, Commissario, Comune?), and three words
with the unglossed sign ʒ (contrasegni, guardia, vegliare), whose value g comes from the word fit, a value from context.

## Transcription doubts

- ʒ (L04, L07 twice) - read: ʒ, value g from the word fit; checked: image, decode; the clerk left a gap in his gloss over it; one checker saw faint gloss ink over it in L04, probably g. Counted as holes.
- final m of "citadella" (L04) - read: m; checked: image, decode; may be a later addition in gloss-coloured ink.
- the two 6 under one stroke (L03, "uanno") - read: 6 6 = nn; checked: image, decode; the clerk read n n.
- "stette" (L03) - read: B Ɛ ℊ (C ℊ; checked: image, decode, transcription; possibly a slip for "strette".

## Remaining gaps

- The code sign Θ— glossed "Com°" (L03) - blocker: no-key-material; one occurrence, and the clerk's abbreviation has no settled expansion.
- contrasegni, guardia, vegliare (sign ʒ) - blocker: too-short; ʒ occurs only in these three words and is never glossed, so its value rests on context.

## Escalation

- [x] siblings: all eleven photographs of DECODE R1924 opened; keys A (the tables first built as A2 and B2), B1 and the P8 key compared; none uses ʒ with a gloss.
- [x] clear-pages: the clear text of the letter frames the cipher; the clerk's gloss is the period reading.
- [x] known-keys: key B1 has the same sign family with other values; it does not give ʒ.
- [x] print: online searches (25 Dec 2026) found no edition; a 1940 Bollettino Storico Pisano article said to concern the Anziani letters of 1494-96 was not found and **has not been checked**.
- [x] key-rebuild: key rebuilt from every glossed unit.
- [x] retry: the unglossed units decoded with the key and judged; nothing further is open on this image.

## Checks

- `python3 targets/pisa1495lucca/count.py` (writes words.tsv, decryption.txt, counts.json).

## Who

Andrew Beling (ajbeling) directed the work. AI agents transcribed, rebuilt the key, counted, translated and wrote this
folder; another AI agent checked the transcription on the image. The decipherment of 1495 is the work of the Anziani's
clerk. The files here are CC BY 4.0.
