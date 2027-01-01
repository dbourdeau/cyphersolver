# delcarretto1576: Alfonso II del Carretto, marquis of Finale, to his agents in Milan, Regensburg, 2 Sep 1576 (catalogue 2164)

Status: read in part (22 Dec 2026: 168 of 184 cipher words certain, 91.3%, after a check on the page; 165 of 182 after the blind second reading, 149 of 182 before it; Brice Dudout).

Class since 1 Jan 2027: **read (at least 75% of the cipher words)**, by the thresholds of README Conventions; the counts are unchanged. Lines that cite the 95% bar are older.

Contributed by Brice Dudout (Europe chiffrée), with Claude Opus 5.5 agents. Catalogue entry **2164** ("Lettera parzialmente
cifrata", no decipherment noted). No decipherment of the time on the leaf; no edition found (see profile.json).

## Document

Modena, Biblioteca Estense Universitaria, Autografoteca Campori, Lettera D, Del Carretto, Alfonso II (sec. XVI), c. 10
(Lodovico Media Library, uuid ca09c927-df47-423e-adbb-dc4fdac1a851). Regensburg, 2 Sep 1576, signed "il principe
marchese del Final"; addressed on c. 10v "Alli Nobili Agenti nri car.mi Lodovico Allaria et Paolo Fenocchio — Milano".
The upper part of c. 10r is 11 cipher lines (L01-L11) with a torn left margin note (M1-M5) and one interlinear insertion;
the rest of the letter is in clear. The neighbouring c. 9 (Vienna, 6 Nov 1574, same agents) is in clear and mentions
letters "in ziffra". The IIIF manifest states no licence: the images were used for study only and none is included here.

## System and key (`key.tsv`)

A substitution of Italian with homophones for the vowels (a = D, m; e = G, O, t, l; o = C, i and the groups oρ / oρo;
i = u, n; u = 7 and ρ with a heavy dot), word division kept, and Latin, Greek-like and digit shapes for the consonants
(h = 4, d = ʒ, f = d, q = barred q, c = q, b = c, p = b, r = e, s = a, t = x, n = k, m = h, g = r, l = ρ, p). An isolated
o is a null. No nomenclator was seen.

The key K_T was broken on lines L01-L08 alone by simulated annealing (4-gram model of 16th-century Italian from other
texts; six seeds identical), with one correction by sense on those lines (d = f), and frozen before L09-L11 were decoded.

## Validation (`validation.txt`)

Held-out lines L09-L11 (54 words), fixed before any calculation. The reference is an independent, fully automatic break
of those three lines alone, frozen before they were decoded with K_T (convergence 0.887 >= 0.60). One measurement:
**character agreement 0.961 against 0.263 for the best of 200 shuffled keys** (thresholds >= 0.85 and >= control + 0.30,
fixed in advance): **validated**. Word agreement 0.852 (not decisive). Reservations: the reference is a machine break,
not a clear text of the time; one held-out word was seen while justifying the tokenisation; the transcription is a
single pass.

## Reading (`reading.md`, `translation.md`)

182 cipher words (block 174, margin 8): 149 certain, 25 probable, 2 restored, 6 unresolved (all in the torn margin).
**174/182 = 95.6% read by sense** (Daniel's rule, restored words not counted): **read**. The probable words depart from
the key by one sign each; several are probably slips of our single-pass transcription (a blind second reading of those
signs has not been done), and "harbbian" (twice, for habbian) looks like a habit of the encipherer.

Content: Beccaria has said that no one could carry out His Majesty's orders better than Count Espinula (Spinola); the
marquis has not failed and will not fail to make the truth known, for the agents' honour and His Majesty's service,
although it is awkward that the man was approved and sent to His Majesty as trustworthy; let the agents do their duty
on their side, for the man is better known to His Majesty and his ministers than is believed, and neither he nor the one
behind him will reach his aim. Beccaria, Signor Pietro and the man in question are not identified.

## Decrypt audit, 16 Nov 2026

The decrypt audit (`research/decrypt_audit/`) re-applied `key.tsv` to `transcription.txt` and compared the letters with
`reading.md`: 33 of 150 words departed (22%), 17 unmarked gaps, all "replaced" (il > o four times, il > u once, e > l twice).

Causes, both artefacts of the audit script, none a defect of the reading:

- Tokenisation (15 of the 17 gaps). `key.tsv` names the groups oPo, oP and oPo./oP. of the transcription as tokens 1, 2
  and 3 (its header, and the header of `transcription.txt`). The script does not know that renaming and applied the key
  sign by sign, so `koPok` gave n-i-l-i-n ("nilin") where the key gives n-o-n. Example: decrypt `chen[ili]nepersona`,
  reading `chen[o]nepersona`.
- Line labels (2 gaps shown, e > l). The script took the `L` of the labels `L06:`, `L08:` in the transcription for the
  sign l (= e) and the `L` of `- L06:` in the reading for a letter. Example: decrypt `comein[e]seruitio`, reading
  `comein[l]seruitio`.

Checked by hand with a separate snippet using the documented tokenisation: `decryption.txt` is reproduced by `key.tsv` and
`transcription.txt` word for word on L01-L11 and M1-M5 (two differences of presentation only: the sign E, which is not in
the key, is printed `?` in `su?i`, and `p'ukxOkxC` is printed as one word `lintento`). The "key decryption" column of
the word-by-word table of `reading.md` agrees with the key for every row (the row `hukna+^en^` was not recomputed). The
149 words with status S have the letters the key gives (case, accents, u/v and the split of `ilconte` apart); the 33
others all carry a mark ({ }, [ ] or the unresolved mark). The line-by-line reading and the table agree. Unmarked
emendations: none found.

Changed: `key_groups.tsv` added, the same key with the four groups written as in the transcription (`oPo.` and `oP.` = u,
`oPo` = o, `oP` = o; source: `key.tsv` header and rows 1, 2, 3, and the `transcription.txt` header); no new value; and it
is listed in `profile.json` `outcome.key_file` beside `key.tsv`. `key.tsv`, the frozen key, is unchanged. No reading,
decryption or translation file was changed.

After: 9 of 158 words depart (6%), 2 unmarked gaps, both the line-label artefact. With the line labels removed from
in-memory copies of the two files the script gives 0 of 148 words departing, 25 marked letters. Nothing remains
unexplained. Not checked: the transcription against the images (still a single pass), and the SHA-256 prefixes quoted
for the frozen files (the repository copies of `key.tsv` and `transcription.txt` carry added headers and do not hash to
them).

## Remaining gaps

- 4 words lost or cut by the tear (M1, M2, M3, and one at the end of L08) - blocker: needs-physical-access; the left edge of c. 10r is torn and only the line ends survive
- 12 probable words: cut at an edge (maiest[à], giudic[io], manca[to], fe[de], minis[tri], [ri]spetto, passerano, bene), and può, nostro, dalli, S.ri - blocker: illegible; the edge is torn, or the sign or word gap is doubtful; a person's reading would settle the last four

Not gaps of this reading (scope): the clear part of the letter is not transcribed here; the persons named in the cipher
(Beccaria, Spinola, Signor Pietro) are not identified.

## Independent check (issue 2421, 14 Dec 2026)

minimumnz, with Gemini 4 Neon (Medium) as an AI tool, made a blind transcription and decode of L01-L11 from the Estense IIIF scan. Reproduced here with a longest-match replay script (not saved): `key_groups.tsv` applied to `transcription.txt` gives the letters of `decryption.txt` on all 16 lines (L01-L11, M1-M5; the punctuation signs not mapped by the key aside), and the blind reading of L01-L11 agrees in sense with `reading.md`.

One claim is **not applied**: the verifier says its blind pass read the key-correct sign in nine of the 25 probable words (meglio L02, far L05, nostro, apporti, difficulta L06, debito L09, per, procura, havranno L11), so that those departures would be slips of our single-pass transcription. The issue gives no sign-level list (which sign in which word, what shape) and no transcription file, and the scan was not opened here, so the nine words stay probable and the 149 / 25 counts are unchanged. A request for the sign list and the blind transcription was drafted for the contributor. If it holds on the tiles (Estense, c. 10r), `transcription.txt` is corrected at those signs, `decryption.txt` regenerated, the confirmed words become sure (149 + n of 182) and the gap above shrinks by n. No person checked the scans.

## Escalation

- [x] siblings: c. 9 (Vienna 1574, same agents) is in clear; cc. 1-8 (letters to the Gonzaga, 1559-65) show no cipher; no other piece in this cipher found online
- [x] clear-pages: no decipherment or clear copy on c. 10r-v or its neighbours
- [x] known-keys: catalogue 'Del Carretto' hits are Ottone del Carretto (Milan, 1520s), another system; alfonso1576 is Alfonso II d'Este, another system
- [x] print: two web searches (4 Nov 2026) found no edition; Cavagna 2012 (La biblioteca di Alfonso II Del Carretto) and the agents' papers in Genoa or Milan were not checked
- [x] key-rebuild: key broken ciphertext-only on L01-L08, frozen, validated once on L09-L11 against an independent machine break
- [n/a] retry: the whole cipher block is read with the frozen key; only the torn margin is left, which no key can restore

## Files

| file | content |
|---|---|
| `transcription.txt` | cipher lines L01-L11 and margin M1-M5, one character per sign shape |
| `key.tsv` | the frozen key K_T, CC BY 4.0 |
| `key_groups.tsv` | the same key with the groups oPo, oP, oPo., oP. written as in the transcription (16 Nov 2026) |
| `decryption.txt` | mechanical decryption with K_T, no correction |
| `reading.md` | the reading (Italian, spelling of the letter), marks, count, word-by-word notes |
| `translation.md` | English translation |
| `validation.txt` | protocol order, the single measurement and its reservations |

## Read share over cipher words only, sure words only (18 Nov 2026)

Rule applied as written in PR #728 (owner's decision of 16 Nov 2026, README Conventions "The read share counts cipher words only"): the share is counted over the words written in cipher, sure words only; a word marked probable {x}, restored [x] or unresolved ‹x›, or carrying one such letter, is a hole; holes are counted by words.

From the reading's own count: 182 cipher words (block 174, margin 8), 149 certain, 25 probable, 2 restored, 6
unresolved (all in the torn margin). Sure words only: **149 of 182 = 81.9%** (the block alone at most about 85%): class
**read -> read in part** (was 95.6% with the probable words as read). Main cause: the 25 probable words, each with one
sign departing from the frozen key and settled by the sense; the decrypt audit (#710) found no unmarked emendation, so
the marks themselves stand. No image re-read. `research/reading_audit/v10_relabel.py` (PR #728 branch) does not reproduce this count: it does not treat {x} or ‹x› as holes, and this reading declares no cipher or clear markup.

Floor for short texts (README, 19 Nov 2026): does not apply, 182 cipher words (the floor is for fewer than 40).

## Blind second reading (22 Dec 2026)

Two blind readers read L01-L11 from the images by sign shape only (`second_reading_2212/`). With the key unchanged, 149 -> **165 of 182** certain words. 19 holes closed, 3 certain words reopened. Eight of the nine words named by minimumnz in issue #2421 are confirmed. The sections above keep the counts of their dates.

## Check on the page (22 Dec 2026)

A third blind reading, by shapes, from two screenshots of c. 10r taken by hand by Brice Dudout, then compared with `transcription.txt`
(`captures_check/`). In L01-L11 it differs at one read sign, one unread edge sign and one figure whose class stays as it was. The margin changed more: M2, M4 and M5
now give *…spetto*, *passerano*, *bene*. Key unchanged. 165 of 182 -> **168 of 184** certain words. The sections above keep the counts of their dates.
