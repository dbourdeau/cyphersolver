# Binasco to Philip II, Genoa, 25 June 1592 — AGS EST,LEG,1424,43 (PARES 3645975), the cipher of Pedro de Mendoza, conde de Binasco

Status: read in part (342 of 399 cipher tokens secure (85.7%); key not validated at the programme's bar; the measured check of 14 Nov 2026 failed its criterion).

Part of the entry [`sessa1593`](../NOTES.md) since 1 Jan 2027 (one key, one entry; Daniel Bourdeau's decision). The profile of this letter before the merge
is `profile_before_merge.json`; its text and its gaps are now in `../profile.json`. Older paths `targets/binasco1592/` mean this folder.

## The sheet of the time (added 1 Jan 2027)
The key is the Spanish office cipher of 1592-1593. Its sheet survives: BnF fr. 3995 f. 97 (`../key92.tsv`). Compared by script:
- **Syllables:** of the 57 values attested here, 56 equal the sheet. 98 is *xo* here, *xi* there. (104 *za* is written 04 with a mark on the sheet.)
- **Code words on both:** ge *aqui*, Tas *Rey*, vos *Roma*, pa *carta*, mu *camino*, cer *manera*, dam *fin*, 61T *tiempo*, mel *dinero*.
- **Open codes that the sheet gives:** `Zim` (ʒim) *lugar*, four places; `rol` *election*, one place; `gim` *fuerça*, one place. All fit: "en este lugar ay un ‹ne› corso",
  "recobrar algunos lugares", "para la election de Rey", "y no huviere fuerças de V.M.".
- **On the sheet, but it does not fit:** `dis` *alli* ("se van haziendo grandes ‹dis›").
- **Proposed from the letter of 1595** ([`../fuentes1595`](../fuentes1595/NOTES.md)), not on the sheet: `dir` *más*, which fits both places ("no salga gente sin su licencia y más para", "no desvelandose ellos en más que en las cosas de sus negocios"); `tur` *oficio*; `xur` *para que*.

These values are **not** yet in the reading file or in the count of 342 of 399. A slip to correct there: in "el dicho [Zim] corso" the transcription (T11) has `ne`, not `Zim`; so `Zim` stands four times, not five.
The sheet is an outside check of the table: the remark "key not validated" below dates from before it was compared.

Sibling of catalogue 754 (Spanish embassy in Genoa, 1565-1603). The 1424,79 row removed earlier as "existing" is the
period decipherment of 1424,78 and serves here as key material only.

## Documents
* **1424,78** (PARES 3646215, duplicate of the letter of 24 Dec 1592, f. 158r-v) is in cipher; **1424,79** (PARES 3646230,
  "Descifrada") is its period decipherment. The pair is the main source of the key (`key_basis/`).
* **1424,1 / 1424,2** (PARES 3645100, 14 Jan 1592; a different hand) and **1424,77 / 1424,76** (PARES 3646209 / 3646201) are
  further cipher / period-decipherment pairs, used as held-out tests and then for learning.
* **1424,43** (PARES 3645975, 25 June 1592, "Carta parcialmente cifrada", same hand as 1424,78) is the target. Its PARES
  description has no "Descifrada en" link (checked 28 Oct 2026), and no decipherment or interlinear gloss is filed with it.
  Its three images were transcribed in one pass (18 + 23 + 7 lines, 729 units; `transcription/`).

## The cipher
A numeric syllabary in rows of five per consonant: b 10, c 15, d 20, f 25, g 30, y 35, h 40, l 45, j 50, m 55, n 60, p 65,
qu 70, r 75, t 80, v 85, s 90, x 95, z 100. Each row runs a e i o u forwards or u o i e a backwards (i always in the middle;
the c, d, g, n, qu, v, z rows run backwards). Marks: '.' = +n, ':' = +r, '^' = +s, a superscript hook = r after the onset,
a dot over 4 = al, a bar = numeral. Letter-signs: 4 = a, n/f = e, v = o, a = u, q = y/i, o = final d. The nomenclator is
written in letters: ge aqui, pal duque, pa carta, num hombre, xor para, Tas Rey, dum Florencia, vos Roma, pel Saboya,
T Señoría, and 21 more learnt on 1424,2/1 (`key_v2.json`).

## Prior art
No target, lead, PR or issue on Binasco or EST,LEG,1424 in this repository (checked 14 and 17 Nov 2026). The 1424,79
decipherment is the only period reading found. We know of no printed edition of 1424,43, but have not searched the printed calendars.

## Held-out measurements reported by the contributor

C02, C03 and C05 are reported results. The held-out pairs, marginal decipherments, scorer and pre-registrations are absent from this record. The filed key hashes to `f1b8730c4d2e9686eb8b2c895dbbf778d8743bcf316d35e50b7d0e1405932878` and contains the later 1424,70 block. The header reports `60d84d31…079d` for the earlier frozen v2 test key.

| Test | Held-out portion | Key | Characters / words | Best of 200 controls | Bar | Verdict |
|---|---|---|---|---|---|---|
| C02, 28 Oct | 1424,2 vs period decipherment 1424,1 (202 words; other hand) | v1 | 0.661 / 0.540 | 0.493 / 0.248 | 0.85 / 0.75 | significant, **below the bar** |
| C03, 28 Oct | 1424,76 vs period decipherment 1424,77 (38 words) | v2 | 0.723 / 0.474 | 0.559 / 0.237 | 0.85 / 0.75 | significant, **below the bar** |
| C05, 14 Nov | marginal period decipherments of the struck-out lines of 1424,70 / 71 (166 units) | key proposal of 11 Nov | M1 0.479 / 0.333; M2 2 of 3 predicted codes exact (p = 0.003), window 2 of 3 | 0.391 / 0.167 | M1 0.85 / 0.75; M2 window >= 0.80 | **failed its criterion** |

C05 stated in its prereg that it was indicative only (fewer than 300 units, the most that survives intact in this hand). Its
pairing of each marginal note with one cipher block, fixed in advance, proved wrong for part of the blocks (the notes also
cover struck-out lines, and block 71a matches clear text in the body). M2 failed because the alignment gave Jem = "duque"
instead of "Gran Duque". A post hoc check on 105 units of 1424,70 reached 0.861 / 0.731. It was made after we had seen the
decoding, so it is not decisive. The C05 blocks are now used up and were not re-run.

Values attested in the period marginal decipherments of 1424,70, independently of the measurement: **hum = gente** (also
hum#), **mel^ = dineros**, **Jem = Gran Duque**, **49T = Su Santidad**; dum = Florencia confirmed; "sa" (before hum) open.

## Reading of 1424,43 (`reading/t43_reading_es.txt`, translation `reading/t43_reading_en.md`)
A Corsican privateer fitted out in a Genoese port (code Zim) is recruiting and carries a letter of recommendation for
Provence. Binasco raises it with the Doge and the Senate. Through his brother Francesco Grimaldi, the vice-legate of
Avignon reports that Montmorency is at Villeneuve, treating with the consuls of neighbouring places to keep them loyal
and to ask them for money to raise men, meaning to join the ‹digue› forces (perhaps Lesdiguières) and to recover places
that Savoy seems to have taken from him. He also reports on the Duke of Lorraine and his sons at Nancy, on the nobility leaning to
Béarn (Henry IV), and on the election and the Parlement of Paris. Finally, the Signoria resolves in council to fortify
Savona, and La Spezia.

Count by Daniel's rule (14 Nov 2026 recount, with hum, mel and Tas/tas from the period glosses): **403 words; sure +
probable 362 (89.8%); supplied 4 (90.8% with them); unread 37.** The secure-only review count on the filed text is **342 of 399 (85.7%)**. Two single-source gloss readings, {dineros} and {gente}, replace conjectural or unresolved words in the first passage and do not increase that secure count. Values proposed on 11 Nov 2026 for the remaining codes (an alphabetical-order
hypothesis for the letter nomenclator) would raise the nominal share to 99.5%. Of the 390 units on which that share rests,
65 depend on unattested values, so those values are **not** counted here.

## Transcription doubts
- none: the one transcription pass of 1424,43 (28 Oct 2026, three files under `transcription/`) marks no sign as doubtful; that pass has not been checked by a second blind pass, which is an open gap (Remaining gaps), so the absence of marks is not a check

## Remaining gaps
- codes Zim, Jas, dir, tur, ne, gim, rol, dis, Jee, qua(e) in 1424,43 - blocker: open-codes; no period decipherment attests them; Zim recurs five times (a place, perhaps "puerto").
- second blind transcription pass over 1424,43 (all three images): the cipher has one pass only, so no transcription doubt is checked against an independent reading - blocker: needs-physical-access; PARES 3645975 answered HTTP 429 during review; left open at the merge (decision by Daniel Bourdeau, 1 Dec 2026)
- validation of the key on a fresh portion of 300+ units in the hand of 1424,78 - blocker: needs-physical-access; the only cipher-decipherment pairs online in legajo 1424 are used up or struck through; the original cipher of 1424,72 (deciphered in 72, the notice says) has not been found online, and the originals (not "Duplicado") of 1424,70/71/72/75 have to be located in AGS Estado 1424-1425 or the Secretaría.

Not part of this target, same hand and system: 1424,54 (17 July 1592; 6 sample lines read), 1425,58, 1426,38-42 and 1422,42
(downloaded, not transcribed). 1424,43 itself has one transcription pass only; a second blind pass is still to do.

## Escalation
- [x] siblings: PARES descriptions or images of 1424,1-2, 5-13, 54, 70-79 opened (28 Oct, 11 and 14 Nov 2026); every intact cipher / "Descifrada" pair found in this hand was used.
- [x] clear-pages: 1424,6, 7, 8, 9, 10, 11, 13, 74 are clear (copies, enclosures or decipherments of letters whose cipher is not in the run).
- [n/a] known-keys: no published key of Binasco's cipher is known; toledo1565 (two-digit homophonic, per catalogue 754) is a different system, so the key was rebuilt from the period decipherments instead.
- [n/a] print: no edition or calendar of Binasco's 1592 letters is known to us; the search went no further than this repository, the PARES notes and the 1424,79 decipherment.
- [x] key-rebuild: key learnt by alignment on three period pairs; nomenclator order hypothesis tested on 351 period code pairs (0 discordances against a minimum of 85 in 20,000 shuffles), values not adopted without attestation.
- [x] retry: 1424,43 recounted with the four period-attested codes (14 Nov 2026); the other codes stay unread.

## Files
* `transcription/t43_p1_cipher.txt`, `t43_p2_cipher.txt`, `t43_p3_cipher.txt`: cipher of 1424,43, one pass.
* `key_v2.json`: key as frozen on 28 Oct 2026, with the values attested in 1424,70 listed apart.
* `key_basis/t78_cipher.txt`, `key_basis/t79_clear.txt`: the training pair.
* `reading/`: reading by Daniel's rule and English translation.

Images: AGS via PARES, not included (study use only).

## Integration of PR #749 (1 Dec 2026)
Decisions by Daniel Bourdeau, 1 Dec 2026, applied by Claude (AI agent) for Daniel Bourdeau.
- **Reading review by the reviewer.** `reading/t43_reading_es.txt` was read as sentences against `reading/t43_reading_en.md`. P1, P1b and P2 hold together as reports (the Corsican privateer recruiting for Provence and Binasco's protest to the Doge and Senate; the vice-legate of Avignon's news of Montmorency at Villeneuve; Lorraine, the election and the nobility leaning to Béarn), with the unread codes (Zim, Jas, dir, tur ...) marked in place in most sentences; P3 (the fortification of Savona and La Spezia) is fragmentary. Grade B, recorded as `reading_review`. Counts unchanged: 342 of 399 sure (0.857).
- **Author note.** The review by "Codex (independent text review)" (29 Nov 2026), run by the contributor, is kept word for word in the note of the `outcome.texts` entry; it is not the reviewer's review.
- **Second blind pass.** Merged with the second blind pass over 1424,43 still to do; it is an open gap (Remaining gaps above, `outcome.gaps`).
- **89.8%.** The PR's title and first description give 89.8% (sure + probable over 403 words, the count of 14 Nov 2026). NOTES and the profile already give 85.7% (342 of 399, sure words only) as the share and label 89.8% as the older count, so nothing was stale here; the merge commit should carry 85.7%.

## Write-up (1 Dec 2026)
Page `docs/binasco1592.html` (Claude, AI agent, for Daniel Bourdeau), with the manifest entry, README row (key recovered based on adjacent plaintext), findings line, SOLVED_CATALOGUE no. 436, SOLVED_RANKING row, key web node `k-binasco1592`, Philip II's portrait (reused) and a reveal of lines T01-T09 decoded group by group with `key_v2.json` (`docs/reveal/binasco1592.json`; mel^ and hum marked uncertain, unvalued codes as ?).
- **Validation.** `validation.tsv` was built at the write-up from `key_v2.json` applied to the three transcription files (rows, marks, letter-signs, codes including the four attested in 1424,70; unvalued codes left out). `docs/_validate.py` (es-golden-age, order 4): 267 read tokens, 104 types; reading -2.062 per letter, random keys -2.943 (z 8.1), shuffled refit -2.006 (max -1.989), annealer -2.049: **underdetermined** (a key fitted to shuffled groups scores above the reading on this short syllabic text). Recorded in `outcome.validation`.
- **Image.** PARES answered HTTP 429 to every request from this environment on 1 Dec 2026, so no crop of the letter is on the page yet.
- Not on DECODE, so no DECODE queue entry. No portrait of Binasco was looked for beyond the site's own set. The claims review of the page is owed.
