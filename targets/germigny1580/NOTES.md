# germigny1580: Constantinople, 1580, Jacques Germigny to Henry III (BnF fr. 16143), key partial, three held-out measures failed

Status: in progress. **Key partial, not validated; nothing read.** Three held-out measures, all failed: 0.616 (view 33, 22 Dec 2026), 0.497 (view 64 lines 7-33, 22 Dec 2026), 0.324 (view 64 lines 1-6, 19 Dec 2026). See "Key K3 and measures 2-3" below. Class: not read (decoded, not read). The sign table is S. Tomokiyo's (Cryptiana); the plaintexts exist already (decipherments of the time in the manuscript, and 17 letters printed by Charriere). What this folder adds is text transcriptions, the values re-fitted on 16 lines, and one held-out measure that **failed** and is reported as it came out.

Credit: Satoshi Tomokiyo for the published table (https://cryptiana.web.fc2.com/code/henryiii.htm); the clerks who deciphered the letters at the time (filed with them in the manuscript); Emile Charriere, *Negociations de la France dans le Levant*, tomes III-IV, Paris, 1850-1853 (public domain; printed clear text, Internet Archive ngociationsdel03charuoft); the Bibliotheque nationale de France for the manuscript. Transcriptions, key fitting and measure: Brice Dudout with Claude agents. No BnF image is in this folder.

## The document

BnF, Manuscrits, Francais 16143 (Harlay, Correspondance de Turquie): despatches of Jacques Germigny, French ambassador at Constantinople, to Henry III, with two systems (1580-81 and 1583-84) in about 133 pieces (views 4-698 of the Gallica copy). Many letters are partly in clear; the enciphered passages are framed by nulls ("Ce non 99 ... 99 non Ce"). The manuscript contains contemporary decipherments (a clear copy on a following view or a marginal one): 17 pairs are printed by Charriere, 20 exist only in the manuscript, and four letters have no known clear text (25 Apr 1581, 2 Sep 1581, 16 Sep 1582, 27 Dec 1583).

## The system (analysis)

Homophonic substitution with a few word signs (que, qu'il, par, la/le, les, ilz) and nulls (99, Ce, non); table published by Tomokiyo, who reconstructed it on BnF NAF 22048 (Henry III's letters to Germigny) and says fr. 16144 has the same cipher. Checked here on views 32 (9 Jan 1580) and 285 (30 Sep 1581) against the decipherments of the time: the identity of the table is confirmed on anchor words (mais, quant, point, proposition, sur, avoir, altesse, requerant, que, qu'il, par), not as a whole. The hand is cursive and the signs share strokes (minims of m/n/u/i, 13/15), so the transcription, not the key, is the bottleneck.

## How it was done

1. Prior art (2 Nov and 19 Dec 2026): nothing in the cyphersolver clone (main at 80afc1b5af5 on 19 Dec 2026), its pull requests or its issues on fr. 16143, Germigny or this letter series; DECODE 19 Dec 2026: "Germigny" and "16143" return 0 records. Charriere (III, note to l. 63868) says the decipherment of the 26 Jan 1580 letter "no longer exists" and was restored by M. de Freville; his key is not published as far as we found. The table is Tomokiyo's. Cryptiana is the only external source searched site by site.
2. 2 Nov 2026: 16 lines (view 32, 15 lines; view 285, 1 line) transcribed in four passes (first reading, independent second reading, consensus after blind sheets answered by Brice Dudout on glyph shapes only, third pass on minims with rules hashed before use). Values fitted by EM alignment seeded with Tomokiyo's table. Agreement of the decoded learning lines with their clear text: 0.64 (table alone 0.50), far under the 0.90 that was set as the condition for measuring. At the time no measure was run and the lines of view 64 were left intact.
3. 19 Dec 2026: PROTOCOLE-GERMIGNY.md hashed (01:58:29 CET); key frozen (4d38038f...); one reading of the six first enciphered lines of view 64 frozen (0b3f83a4..., 01:58:42 CET); then the printed text of Charriere was used for the single measure run. AVENANT-1.md (hashed before the measure) fixes the clear window to the first 6000 characters of the printed letter.

## Names in the freeze lists

`m2/GEL-1.sha256` names `outils/dec.py` and `outils/mesure.py`, and `m3/GEL-3.sha256` names `../outils/dec.py`. These are the files now at `m2/dec.py` and `m2/mesure.py` (same hashes, checked in the review of PR #3034, 22 Dec 2026).

## Freeze: local only

The convention of pull request #1014 (freeze manifest out of the machine before the measure) was **not respected**: hashes are in local files; their first public appearance is this pull request.

## Measure (one, 19 Dec 2026)

Six first enciphered lines of view 64 (letter of 11 Feb 1580): 325 units, 238 decoded letters. **Characters 0.324**; best of 200 shuffled keys 0.335 (median 0.300). Criterion (>= 0.85 and >= best witness + 0.30) **not met**; the key does not stand out from chance on these lines. Words not computed.

Reading of the result: this tests the transcription and the key together. The transcription of the held-out lines is a single rough pass by a model, on a scan where in-sample agreement was already 0.64; the clear window is a noisy OCR of the 1850 edition and may not start where the enciphered lines start (Charriere prints the letter from "Sire, ... m'avoit commande"). A failure here does not show that Tomokiyo's table is wrong for this letter. It shows that nothing in this folder validates a key on held-out text.

Deviations: the printed Charriere text was opened before the measure to locate the start of the letter (as `AVENANT-1.md` says). The protocol said "whole letter" as clear text; the avenant (before the measure) cut it to 6000 characters for run time. The agent had seen the clear header of view 64 on a thumbnail (the clear opening of the letter), not the decipherment of view 72 or Charriere's text, before freezing.

## Replay

`python3 -I replay_germigny.py` checks three hashes, recomputes the 0.324 from `decodage-V-K1.txt` and `V_clair_window.txt` and prints it beside the stored witnesses (`temoins.json`, not recomputed: the decoder is in the private working folder).

## Files

`K1_key.tsv` (frozen values and EM counts), `TOMOKIYO-TABLE.tsv` (published values, not ours), `A.txt`, `A_clair.tsv`, `V.txt`, `V_clair_window.txt`, `decodage-V-K1.txt`, `temoins.json`, `MESURE-V-K1.txt`, `CLE-GELEE.json`, `PROTOCOLE-GERMIGNY.md`, `AVENANT-1.md` and their `.sha256`, `replay_germigny.py`, `SHA256SUMS`.

## Remaining gaps

- transcription of glyph forms: in-sample agreement 0.64; minims and 13/15 forms - blocker: workable; a second human reader of the signs, or the duplicate of the same letter on views 233 and 237, would settle forms.
- 16 of the 17 printed pairs and the manuscript-only pairs not transcribed - blocker: workable.
- four letters with no clear text (25 Apr 1581, 2 Sep 1581, 16 Sep 1582, 27 Dec 1583) not read - blocker: not-attempted; they are the only possible new readings.
- the 1583-84 system not examined - blocker: not-attempted.

## Escalation

- [x] siblings - the 133 pieces of the volume were listed and paired (APPARIEMENT, kept in our working folder, not in this folder).
- [x] clear-pages - the contemporary decipherments and Charriere give the clear text.
- [x] known-keys - Tomokiyo's table used as prior.
- [x] print - Charriere III-IV used; Freville's work not found published.
- [x] key-rebuild - EM alignment on 16 lines, frozen, measured once.
- [n/a] retry - not re-fitted after the single measure, by protocol.

## Next

A second reader of the signs on high-resolution crops; transcribe the duplicate pair of views 233 and 237 to fix forms; only then re-measure on a fresh held-out pair (three of the 17 printed pairs are still unused) with a new protocol.


## Key K3 and measures 2-3 (22 Dec 2026)

**Measure 2 failed: 0.616 for a bar of 0.85.** The earlier diagnosis (glyph forms are the bottleneck) held for views 32 and 64, not for the whole volume: view 46 (letter of 26 Jan 1580, enciphered in full, clear text printed by Charriere III, p. 855-857) is written in a clean hand. The table was completed by eye on 10 of its lines (`m2/APPRENTISSAGE-f46.txt`), starting from Tomokiyo's table, into `K3_key.tsv` (81 entries, among them 15 word signs: que, de, le, la, dit, roy, vostre, vostre maieste, bassa, qu'il, par, faict, pour, qui, est; and 6 nulls). The learning lines decode straight, e.g. "acheminapremierementpourdisposerdetantplusleditscemisi", "letreizeiesmeduditieretournayaudit aluchaly".

- Measure 2 (`m2/`): protocol, key and scripts hashed (`m2/GEL-1.sha256`, 00:35:45 UTC) before view 33 was enlarged; the 20 enciphered lines of view 33 (letter of 9 Jan 1580, not used for learning) transcribed once, knowing the key, without the clear text, and hashed (`m2/V-f33.sha256`, 00:36:47 UTC). Decoded with the frozen key and aligned, as one block, with Charriere's raw Internet Archive OCR (III, l. 63517-63792): **characters 0.616**, best of 200 permuted keys 0.313 (median 0.281). Margin met, bar not met: **fail**. The decoding is continuous French that follows the letter (quotations normalised; the raw output is `m2/decodage-f33.txt`: "...que ce seigneur ne se veult engaiger ny se laisser ouvertement entendre en ce faict...", "il a cogneu que son altesse ne veult respondre precisement mais que lors qu'il verra la guerre ouverte vostre maieste le trouvera prest a secourir"). Post hoc (`m2/diagnostic_par_ligne.py`, not a measure): the printed letter is interleaved with editor's notes in the OCR; aligned line by line the same decoding scores 0.799 (best witness 0.443), and the learning lines themselves 0.830, which suggests that raw OCR and modernised spelling hold the score down.
- Measure 3 (`m3/`, the last one allowed): a new protocol (`m3/PROTOCOLE-3.md`) lists what changed since measure 2 (line-by-line alignment; reference = the contemporary decipherment; 7 signs learnt on view 33 added: P=n, s1=d, pp=est, cc, fx=p, rt=z, hash=qui; thresholds unchanged), hashed with the key before view 64 was opened (`m3/GEL-3.sha256`, 00:40:11 UTC). Lines 7-33 of view 64 (letter of 11 Feb 1580; lines 1-6 were spent on 19 Dec) transcribed once and hashed (`m3/V-f64.sha256`, 00:47:42 UTC). Gallica refused view 72 (HTTP 403), so the reference is Charriere's text of the letter (III, l. 64115 ff.), OCR-corrected by a separate agent that saw neither cipher nor key (`m3/REFERENCE-charriere-11fev1580.txt`, hashed 00:49:10 UTC). **Characters 0.497**, best of 200 permuted keys 0.425 (median 0.338): **fail**, close to chance. Measure 3 hardly tests the key: the one-pass transcription is bad. The page is stained and softer than views 33 and 46, but that is not the main cause: line 7, checked again on the image after the measure, is legible and reads 'd'empescher ceste negotiation de paix pourveu qu'elle ne portast', as in Charriere, where V-f64.txt has a garbled string. The reader misread shapes and joined half-line crops loosely. The failure stands; the transcription is left as frozen. Only fragments such as "pour", "que", "mariglian", "despaigne" come through.

Models: the work of November and 19 December 2026 was recorded without a model id ("unknown"). On 22 December the session ran under two ids, as stated by its own system context: claude-opus-5-6 (key K3, view 33, measure 2, protocol 3), then claude-opus-5-5 (the transcription of view 64 as frozen, measure 3, first commit), then claude-opus-5-6 again (these corrections). The id of the separate agent that corrected the OCR was not recorded.

Deviations: view 64 carries a few letters of decipherment between the lines, visible to the reader and not used on purpose; one model reader made the key and both transcriptions, knowing the key (meaning may have steered the reading of shapes); the reader saw a 1000-px thumbnail of view 33 and of view 64 before transcribing; the reference of measure 3 is a printed edition, not the decipherment of the time. Freezes are local (convention of PR #1014 not met). No BnF image is in this folder.

Replay: `python3 -I m3/mesure3.py m2 m3/CLE-V3.tsv m3/V-f64.txt m3/REFERENCE-charriere-11fev1580.txt` (numpy) gives 0.4967 / 0.4247. Measure 2 reads the full IA OCR file of Charriere III (sha256 c76c66eb...ef56) by line numbers: `python3 -I m2/mesure.py m2 m2/CLE-V2.tsv m2/V-f33.txt <t3.txt>`; the slice it uses is `m2/CHARRIERE-III-OCR-l63517-63792.txt`.

Next: an independent, careful second reading of view 64 (its lines are spent as a held-out test, not as a text), or a fresh protocol on a clean page with its own decipherment of the time (for instance views 110 and 114, letter of 3 Mar 1580), would show whether K3 holds. The four letters without known clear text are still unread.

Prepared with Claude agents, for Brice Dudout.
