# Baldovino del Monte to Cosimo I, Rome, 14 March 1555 (catalogue 2345): figure cipher with a two-layer nomenclator, deciphered with the key of his earlier deciphered letters

Status: read (maintainer review of 10 Dec 2026, round 33: 133 of 138 cipher words read, 96.4%; two codes with no witness, one word at the gutter and two writer's slips open)

Archivio di Stato di Firenze (ASF), *Mediceo del Principato* 443, cc. 678r-679v (ASF PAD images 602630-602633, 2000 x
2829 px, `mdp_carteggio_universale/443/1362_C_678_R.ptif` to `1365_C_679_V.ptif`). Baldovino Ciocchi del Monte, brother of
Pope Julius III, to Duke Cosimo I de' Medici, Rome, 14 March 1555, nine days before the Pope's death (23 March 1555). c. 678r-v
clear; c. 678v last line and c. 679r lines 1-6 cipher (block 1), the clear close and date, then a postscript of 10 cipher lines
(block 2), signed "S.re Bal. de monte"; c. 679v address. No decipherment is written on or with the letter (catalogue vetting
of 6 Nov 2026). Catalogue 2345, class A.

**Contributed by Viktor Kvant (ORCID 0009-0005-3886-6007, Tydverk; GitHub: Precatio), PR #1690 and issue #1691, 10 Dec 2026**,
with AI agents. Files as sent: `README.md`, `key.tsv`, `words_c678v_c679r.tsv` (one row per cipher word: groups, key output,
reading, source, status), `decryption.txt` (key output, marked reading, his diplomatic transcription of the whole letter and an
English translation), `blind_pass1_reader_a.txt` and `_b.txt`, `relabel_checks.md`, `verify_replay.py`, `verification/`
(two `tools/holdout` runs with RFC 3161 tokens). Made here (round 33): `transcription.txt` (the groups of his word table, one
manuscript line per row), `decryption_key_output.txt` (key applied group by group, unedited), `reading.txt` (the letter with
the clear text in ⟨⟩ and the holes marked by our rule), `translation.txt` (his translation adjusted to the reading), `replay.py`.

## The key and where it comes from

A run-on figure cipher: two-digit letters (01 c, 02/04 a, 03 d, 08 b, 25 l, 27 z, 29 p, 33 f, 35 m, 39 r, 43 g, 45 n, 49 s,
59 t; vowels 13/3 e, 15/5 i, 17/7 u, 19/9 o, the one-digit forms used from January 1555), a few syllables and words (4 qua,
37 et, 47 con, 98 per), a tall 6/b sign as null between groups, and a nomenclator in two layers: undotted codes for names and
titles (14 papa, 24 imperatore, 34 re ...) and codes with a dot over the first digit for common words and cities (12. quello,
22. che, 24. non, 32. siena, 42. sanesi ...). `key.tsv` has 49 entries, each with its witness in two earlier letters of
Baldovino to Cosimo that carry a decipherment of the time: Mediceo 436 cc. 849r-850r (21 Dec 1554) with its decipherment at
c. 851r, and Mediceo 443 c. 78r-v (6 Jan 1555) with c. 79r. No value is taken from catalogue 2345; the two undotted codes 42
and 72 that occur in it and in neither sibling are left without a value.

Outcome method: **key recovered from external plaintext** (the key was rebuilt by the contributor from the decipherments of
the time of two other letters, then applied to this one, which has none).

## Checked here (round 33, 10 Dec 2026)

- **Replay.** `verify_replay.py`: 138 words, 759 tokens, 0 mismatches against `key.tsv`. `docs/_replay.py` (our adapter
  `replay.py` over `transcription.txt` and `reading.txt`): reproduces, every difference marked (word codes in another
  inflection, questo/queste, tanto/tanta, quello/quelli, declared as polyphony).
- **Held-out tests** (`python tools/holdout/check.py baldovino1555`: 2 results, valid; order shown by RFC 3161 tokens,
  manifests stamped 10 Dec 2026 07:52 UTC, results committed after; TSA chain not verified here):
  H1, key from 436 and 443 c. 78r, scored on c. 78v against its decipherment c. 79r: char 0.7538, best of 200 controls 0.1971
  (bar 0.70), validated. H2, key from 436 and 443 c. 78r-v (`key_v2.tsv`), scored on the bare blind transcription of 2345:
  lexicon share 0.6317, best control 0.2563 (bar 0.5063), validated. The final `key.tsv` equals `key_v2.tsv` except that it
  splits dotted 42. (sanesi) from undotted 42 and drops four undotted forms (12, 22, 32, 54) that the dotted layer replaces: it
  only removes values after the test, it adds none.
- **Image.** c. 679r fetched from ASF PAD (DeepZoom tiles, 2000 px). Line 1 of block 1 (`03 5 b 01 b 04 7 b 02 39 45 3 12. 29
  9 01 9 22. 49 5 29 7 b 9 ...`, *di cauarne quello poco che si puo*) and line P01 of the postscript (`5 45 b 59 3 45 b 03 9 b 03
  9 b 08 9 45 5 b 49 5 35 b 9 25 9 01 ...`, *intendo do bonisimo loco*) agree with the transcription, including the 2 of 29
  in *poco* that blind reader A missed (relabel 3) and the writer's *do* for *da*. The other relabels in `relabel_checks.md`
  (8 digit or dot changes, 16 regroupings that change no digit) were not each compared here; the dots over the first digit
  are hard to see at 2000 px.
- **Two blind readers.** 99.55% agreement on 1,116 glyphs by his record (5 single-character differences); not re-measured.
- **Recount by the read bar** (supplied or corrected letters are holes): 138 cipher words; holes the codes 42 and 72 (no
  witness), *cerca[to]* (the last groups run into the gutter; he counts it as a hole too), *d[a]* (written 03 9, *do*) and
  *d[e]l* (written 03 25, *dl*; he counts it as read). **133 of 138 read, 96.4%** (block 1: 57 of 60; block 2: 76 of 78). His
  own figure, 134 of 138, counts *dl* as read. The letter is read.
- **Prior art.** Catalogue vetting of 6 Nov 2026 (known.py and DECODE, Cryptiana, Lasry's GL.htm, Desjardins III, the ASF
  inventory, web searches): no key or decipherment of this letter; the ASF key attributed to Baldovino (Cifrari II serie)
  is not online and, per the inventory, does not fit 443 c. 78. No reading existed before this one (first break).

## Reading

Block 1: Ascanio della Corgna, who has spoken with the French ambassadors, thinks that their show of preparations only
aims to make the Sienese hold out to the last hour, so that the [42] stays tied down in Tuscany and does not go to help
Piedmont. Block 2 (postscript): letters from Montalcino say that the [72] distrusts *mastro Ambrosio*, to whom he had told the
preparations for the defence of Siena and a plot (*un tratato*) he had in Piombino; since Ambrosio came back from Florence the
garrison of Piombino has been increased. The contributor suggests the Marquis of Marignano or the army for [42], Piero Strozzi
for [72]; the text does not give them.

## Remaining gaps

- code 42 undotted (block 1, l. 4, *l' [42]*) - blocker: no-key-material; occurs once, in neither deciphered sibling; the ASF key (Cifrari II serie) is not online
- code 72 undotted (postscript, l. 2, *l' [72]*) - blocker: no-key-material; occurs once, in neither sibling
- *cerca[to]* (c. 678v l. 20): the last groups run into the binding - blocker: illegible; the gutter on the PAD scan; the original could settle it
- *d[a]* written *do* and *d[e]l* written *dl* - blocker: illegible; the writer's own slip and abbreviation, read as written

## Escalation

- [x] siblings: Mediceo 436 cc. 849-851 and 443 cc. 78-79, both deciphered at the time, are the key source; c. 677 and c. 680 are unrelated (vetting)
- [x] clear-pages: no decipherment on or beside cc. 678-679 (vetting, neighbouring carte checked)
- [x] known-keys: the key of the two deciphered siblings applied; the ASF Cifrari key is not online
- [x] print: Desjardins III, the ASF inventory, Cryptiana, GL.htm (vetting): nothing for this letter
- [n/a] key-rebuild: 42 and 72 occur once each and in no sibling; context alone would fill them, which our rule does not count
- [n/a] retry: every word was replayed with the key (round 33); nothing left to retry

## Transcription doubts

- 29 (c. 679r l. 1, *poco*) - read: 29; checked: image, decode, transcription; blind reader A missed the 2, reader B and the image have it
- 03 9 (c. 679r P01, *da*) - read: 03 9 = do; checked: image, decode, transcription; the writer wrote do; counted as a hole
- the other relabels of `relabel_checks.md` (37 for 57, 59 9 at the gutter, 13 for 03, 59 for 19, 22. for 12 twice, 04 39 for 4 39) - read: the contributor's adjudication; checked: decode, transcription; not each compared with the image here (only lines 1 and P01 were)
- 59 9 (c. 678v l. 20, *cercato*) - read: the gutter; checked: decode; counted as a hole

## Credits

Viktor Kvant (Precatio), with AI agents: transcription (two blind readers), the key from the two deciphered siblings, the
held-out tests, the word table, the reading and translation. The decipherments of the time in Mediceo 436 c. 851 and 443
c. 79 are the plaintext the key rests on.
