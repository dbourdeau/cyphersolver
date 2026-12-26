# genova1580: Pedro de Mendoza to Philip II, Genoa, 27 November 1580 (AGS Estado 1413,183)

Status: read with a published key. 382 of 389 cipher words (98.2 %, truncated). The text is not new to the archive: a decipherment of the time exists.

## Document
- Archivo General de Simancas, Estado, leg. 1413, no. 183 (PARES 3666002): "Carta de Pedro de Mendoza, embajador en Génova, a Felipe II, rey de España". Three written pages and the end of a fourth; 45 lines wholly or partly in cipher, in four blocks between clear paragraphs. No. 184 (PARES 6691484) is the duplicate; not seen.
- **The decipherment of the time**: the PARES notice says it is at Estado 1413, 181-182. It was not consulted, before or after the reading, and is not used here. Comparing it with this reading is the best check left.
- Images: PARES, viewed on 25 December 2026. Not included here. Source: España, Ministerio de Cultura, Archivo General de Simancas.

## The key
Cipher Cp.30 of Philip II, as printed by S. Tomokiyo (Cryptiana, "Spanish Ciphers during the Reign of Philip II", after Devos), with his table of the same cipher from the letter of Juan de Borgia (1579). `key_frozen.tsv` is that table, copied before any image of this letter was opened, with three additions:
- the code words of `targets/idiaquez1577/key.tsv` (the same embassy, 1577); only 145 with a cross, V.Md., occurs here;
- v = u, not r (learnt on lines p1_01 to p2_09 only: *Claudio*, *yua urdiendo*);
- a small 2 over a sign marks a sign the clerk cancelled (six times; the right sign always follows).

How it works: a number or a letter is a consonant; a mark after it is the vowel (cross a, dot e, 6-loop i, hook o, stroke u); a mark above adds n (caret), s (bar), r (breve) or l (tick); two dots above double the consonant. Letters stand for themselves. 7 is c, ç and ch.
`key.tsv` adds the written forms `145_*`, `48U_` and `V^os` (the last two are plain figures and the escudo sign, not cipher).

## The test
Two AI copyists transcribed the 45 lines without the key; they were told neither the language nor the subject, though two or three crops show a few clear words (`transcription_pass_A.txt`, `_B.txt`); a third settled their differences on the image, also without the key. The result was frozen (`transcription_frozen.txt`, SHA-256 f09b257f...) before anything was decoded. The table and the reading rules were settled on the first 15 lines and frozen (`key_frozen.tsv`, SHA-256 f8a41604...). The other 30 lines were then measured once (`heldout_result.txt`).

Criterion, written before the images were opened: at least 80 % of the signs have a value; mean log-probability per letter (order-4 model of Don Quijote, `targets/esp318/lit/quijote.txt`) above 200 keys with shuffled consonants (C) and 200 with shuffled vowels and marks (V); z(C) at least 4; margin over the best V at least 0.30.

| 30 held-out lines | result |
|---|---|
| signs with a value | 494 of 499 |
| score, this key | -2.187 |
| best of 200 C keys | -3.226 (z 5.28) |
| best of 200 V keys | -3.096 (margin 0.90) |
| criterion | met |

Limits: the hashes were made locally and were not published before the measurement. The AI agent that settled the reading rules had seen all the pages at reading size. Three other tables were tried on the first 15 lines and gave a value to fewer signs than Cp.30 (257 of 261): `targets/idiaquez1577/donjuan` 149, an unpublished table of ours for this embassy 194, Cg.12 (`targets/sfondrati1583`) 131.
Repeat it from the repository root: `python3 -I -B targets/genova1580/scripts/measure.py targets/genova1580 targets/esp318/lit/quijote.txt heldout`.

## Reading and count
`reading.md`, `translation.md`; `decryption.txt` is the raw output of `key.tsv` on `transcription.txt`. `scripts/build.py` rebuilds both and counts the words (`COUNTS.txt`).
- On the frozen blind transcription, before any correction: 351 of 389 words come out letter for letter (90.2 %).
- After the corrections in `corrections.tsv`, each checked on the image but made **with the sense known**: 382 of 389 (98.2 %).
- Main correction: the copyists wrote 22 (r) for a second shape, 12 (h). A further AI reader, given only the positions and the shapes, sorted all 50 signs concerned: it put all 18 signs corrected to 12 in the short-stem class, and none of the signs left as 22. Two more fell in that class, in *va* and *segura*; both words are counted as doubtful (`shape_test.txt`, `shape_answers.txt`; V = 12, Z = 22, X = r).

## Transcription doubts
- p1_01 `24+` (*desbaratado*) - read: ta; the cross has an ink-filled loop and could be 24@ (ti); checked: image (enlarged, a blind reader saw both marks), decode; left doubtful.
- p2_01 *porfie* - read: pofie, no mark above 20e; r supplied; checked: image (enlarged), decode.
- p2_04 *algo* - read: ango (caret over a); l supplied; checked: image (enlarged), decode.
- p2_04-05 *occasion* - read: occabion (8@); s supplied; checked: image (enlarged), decode.
- p2_22 `v+` (*va*) - read: va; could be `12+` (*ha*); checked: image (copyist B and a blind shape test differ), decode; left doubtful.
- p4_03 *segura* - read: segura; the third sign is cramped, 22, r or 12; checked: image, decode; left doubtful.
- p4_05, a second `20e` lost at the join of two half-images - read: restored; checked: image (a blind reader confirms two), decode.

## Remaining gaps
- One code, 88 with a cross above (p2_05): "queda aduertida de mi esta [88]". The feminine and the sense suggest *Señoria* or *Republica*; `idiaquez1577` has 8 with a hook and a cross for Señoria - blocker: no-key-material; the decipherment at Estado 1413, 181-182 should give it.
- Six words with a slip of the clerk or a doubtful sign (listed above) - blocker: needs-physical-access; the decipherment of the time, or a sharper image.

## Escalation
- [x] known-keys: Cp.30 settles the letter.
- [x] retry: every doubtful sign looked at again, enlarged.
- [x] prior art in this repository: the shelfmark was only in the PARES search lists (`research/pares_ags`, `research/sweep_2026-11_*`).
- [ ] siblings: the duplicate, 1413,184, not seen.
- [ ] clear-pages: 1413, 181-182, not seen.
- [ ] print: no printed edition was searched for beyond the repository and Cryptiana.

## People and places
As the letter names them; identifications not checked against other sources: Count Claudio de Landi, holder of Bardi and Compiano; the Duke of Parma; the "Duke of Florence" and "gran duque", one and the same in the letter; "Anselmo", who held strongholds at Saluzzo.

## Sources and credits
- S. Tomokiyo, https://cryptiana.web.fc2.com/code/spanish3.htm (Cp.30, and the cipher with Juan de Borgia, 1579).
- `targets/idiaquez1577` (WAINUT; key by Brice Dudout), for the code V.Md.
- Work by Brice Dudout with Claude agents, 25 December 2026. No person has checked the transcription or the reading.
