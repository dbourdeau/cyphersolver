# An unsigned telegram to Venustiano Carranza, 5 May 1916, in the key of the Agencia Confidencial in Washington (catalogue 5663)

Status: read in part, 13 of 16 cipher words (81.2%), every gap with an outside blocker (key recovered from ciphertext-only by akmathes, PR #1893). Written up 17 Dec 2026 (`docs/washington1916.html`); the claims review is pending.

Class since 1 Jan 2027: **read (at least 75% of the cipher words)**, by the thresholds of README Conventions; the counts are unchanged. Lines that cite the 95% bar are older.

The key, transcription, decryption, reading and translation are akmathes's (Allen Matheson), from PR #1893
(`targets/fapecft1916_more/`, head 93691b94c, 13 Dec 2026), issue #1885. This folder holds the one telegram of that
pull request in this key (one key, one folder: the review of #1893, point 1). The files are copied byte for byte from
that head (`SHA256SUMS.txt`); only `replay_config.json` and `controls.json` are cut down to this key.

| Telegram | Date | From → to | Cipher words | Holes | Read | English |
|---|---|---|---:|---:|---:|---|
| [5663](reading_5663.md) | 5 May 1916 | unsigned on the surviving sheet → Venustiano Carranza | 16 | 3 | 81.2% | [English](translation_5663.md) |

## The document

Catalogue 5663. FAPECFT, Fondo Álvaro Obregón, inv. 76 f. 48; University of New Mexico facsimile, fapecft item 502, PDF
p. 48 ([scan](https://econtent.unm.edu/digital/api/collection/fapecft/id/502/download#page=48)). A sheet addressed to
Carranza from the Ciudad Juárez talks, with the key named in clear before the cipher ("Agencia Confidencial
Washington", as akmathes and the catalogue entry give it); two cipher runs of five-letter groups (95 letters) between
clear text. The sheet breaks off at `act` and carries no signature; a continuation is not among the scans.

## What the telegram says

"Since time is of the utmost importance to us in this matter, the arrangement meets that requirement in my view and
immediately enables our Government to import a large quantity of munitions that are being held ..." The cipher carries
the two framing clauses (*como el factor tiempo en este asunto es importantísimo para*; *importación gran cantidad
municiones detenidas act[...]*); the middle is in clear. akmathes reads it as linking the urgency over munitions to
approval of the withdrawal arrangement then being negotiated with General Scott.

## The key

A reciprocal letter substitution in twelve pairs ([keys/washington.json](keys/washington.json)); V and Y have no value
in this text. akmathes fitted it to the two cipher runs alone with Spanish scoring and reciprocal closure.

Method: key recovered from ciphertext-only.

Tests recorded by akmathes ([controls.json](controls.json)): the combined fit scores −4.983 log10 per five-gram over 87
windows; the best of 1,000 order shuffles −6.850 and of 1,000 random reciprocal keys −7.237; the unrelated Palermo key
gives −7.592. Fitted on the last 45 letters alone, the key agrees with the combined fit on all 48 shared-symbol positions
of the first 50; the reverse test agrees on only 9 of 40, so the evidence rests mostly on the second run. Three planted
reciprocal passages were recovered at 98.95%, 100% and 97.89%. No external timestamp exists for these runs. With 95
letters the key is short-text evidence; no second text in this key is known.

## How to read the texts

[transcription_5663.txt](transcription_5663.txt) keeps the groups of the sheet; [decryption_5663.txt](decryption_5663.txt)
is the key's output, unedited. In [reading_5663.md](reading_5663.md), ⟦ ⟧ encloses what was sent in cipher, square
brackets mark every letter not the key's output, `[...]` the break. Counting: each word inside ⟦ ⟧ is one cipher word; a
word touched by a bracket is a hole (`counts.py`).

## Transcription doubts

- dark mark after `DXWPM` (f. 48, second cipher row) - read: a cancelled or separate mark, not transcribed; checked: image, decode, two image passes (akmathes); both passes agree on the other 95 characters.
- `EATEA` and `TIAIM` - read: as transmitted, decoding to *eatea* and *tiaim*, where the sense needs *este a(sunto)* and *(importan)tísimo*; checked: image, decode (akmathes); the reading marks *e[s]te* and *importantí[s]imo*.

No person has compared the transcription with the scan; the scan was not reopened in this integration.

## Remaining gaps

- *e[s]te*, *importantí[s]imo*: the key gives a for s twice - blocker: needs-physical-access; the sheet has `b` at both places (contributor's image check), a slip with no parallel or a value the 95 letters cannot settle; a sending copy would decide; none is among the scans (the COLMEX digitisation is reported by the catalogue vetting to carry the same ciphertext, so it is not known to be another copy).
- *act[...]* and the rest of the telegram - blocker: needs-physical-access; the surviving sheet stops; the continuation and the signature are not among the scans.
- V and Y have no value - blocker: too-short; they do not occur in the 95 letters.

## Escalation

- [x] siblings - item 502 holds other telegrams of 5 May (5658–5664: BZBK telegrams in `carranza1916`, 5661 in `alvarado1916`); none is in this key or continues this sheet. The catalogue vetting of entry 5663 (8 Dec 2026) found an El Colegio de México digitisation with the same ciphertext; it was not compared here, and it is not known to be a separate copy.
- [x] clear-pages - the clear text of the sheet, with the key's name, was read; no decipherment of the time is written on it.
- [x] known-keys - the unrelated Palermo key was scored on the same text as a control (−7.59 against −4.98 for the fit); the numerical tables of the correspondence do not apply to letter groups.
- [x] print - the Cyphersolver submissions and FRUS 1916 were searched by akmathes; the full Fabela and Narváez (2019) editions have not been seen.
- [x] key-rebuild - every letter of the text has a value; the two open letters do not occur.
- [x] retry - each run was refitted alone (above); the two s-for-a places remain.

Escalation re-run on 17 Dec 2026 (round 12 of the review): the catalogue and `research/leads.json` were searched for
"Agencia Confidencial" and other letter-group telegrams of May 1916; none is in this key. The catalogue vetting of
entry 5663 (8 Dec 2026) describes the El Colegio de México digitisation
(<https://repositorio.colmex.mx/downloads/tq57nt46m?locale=es#page=48>) as an exact parallel with the same
ciphertext; a second image of the same sheet cannot show a different letter where the sheet itself has `b`, and the
contributor's image check reads `EATEA` and `TIAIM` as transmitted. It was not opened in this session (a 16 MB PDF
download, not authorised here). The holes are 3 of 16 words, so the short-text floor (at most 2 holes) does not apply.

## Prior work

No reading of this telegram was found in the GitHub submissions #1845, #1854, #1857, #1861, #1883 and #1902 (review of
#1893, 11 Dec 2026). Fabela and Narváez (2019) have not been checked, so `prior_solution.exists` is "unknown".

## Sources and rights

The original is in the Fondo Álvaro Obregón of the Fideicomiso Archivos Plutarco Elías Calles y Fernando Torreblanca
(FAPECFT). The University of New Mexico provides the facsimiles and names FAPECFT as the rights holder, with the digital
surrogates under CC BY-NC-ND 4.0 ([UNM rights record of the same series, item 504](https://econtent.unm.edu/digital/api/singleitem/collection/fapecft/id/504)).
The scan is linked, not copied.

## Reproduce

```sh
python3 targets/washington1916/replay.py --check
python3 docs/_replay.py washington1916 --check
python3 targets/washington1916/counts.py
sha256sum -c targets/washington1916/SHA256SUMS.txt
```

## Independent verification (1 January 2027)

(Maintainers' note, 1 Jan 2027: this section is the contributor's account. The blind copy itself was not submitted, so the comparison cannot be repeated from the folder. The transcription and the comparison were made by an AI model. In the review the scripts gave the figures below. The scan was not opened in the review.)

Independent verification performed by Jakub Frąckiewicz (`kubafracek`) with Gemini (Google Antigravity). This is an AI-assisted visual and computational check, not a human sign check; no person has independently audited the signs against the scan.

- **Blind transcription:** The primary facsimile (UNM FAPECFT item 502, PDF p. 48) was downloaded directly and rendered at 300 DPI and 600 DPI with PyMuPDF. Line strips of both cipher passages were transcribed blind before opening any repository transcription, key, reading, or notes. Token-for-token comparison against `transcription_5663.txt` gave an exact 95/95 match across all 19 five-letter groups (16 distinct letters, 0 discrepancies).
- **Zoomed visual checks (600 DPI):**
  - The mark after `DXWPM` on the second cipher line is a hyphen followed by a heavily overstruck character (likely a cancelled `Q`), sitting outside the five-letter grouping and properly excluded from the transcription.
  - Both `b`-for-`d` anomalies (`QBPQB` → literal `eatea` for `este a(sunto)` and `PJBJO` → literal `tiaim` for `(importan)tísimo`) are unambiguously typed as capital `B` on the sheet, distinct from `D` (as in `QDJOT`), confirming they are original transmission or typing slips rather than transcription errors.
  - The header (`C. Juárez, mayo 5 de 1916.`, `Clave Agencia confidencial Washington. Viernes.-`, matching Friday 5 May 1916), interspersed clear text, and bottom-margin truncation at `BDBRP` (`asact`, unsigned) match the scan.
- **Key, integrity, and automated checks:** `keys/washington.json` was verified as a 24-letter reciprocal substitution (12 pairs; 4 pairs `c↔r`, `d↔s`, `m↔o`, `p↔t` attested in both directions in the ciphertext, 8 pairs attested in one direction with reciprocal closure, V and Y unattested). All 11 files listed in `SHA256SUMS.txt` match their recorded SHA-256 digests (LF-normalized). Re-running the repository scripts confirmed:
  - `targets/washington1916/counts.py`: 13 of 16 cipher words, 3 holes (81.2%), ok.
  - `targets/washington1916/replay.py --check`: `decryption_5663.txt` and `validation.tsv` match.
  - `docs/_replay.py washington1916 --check`: 93/95 units exact (97.9%), 14/16 words exact (87.5%), 2 marked differences, 0 unmarked (`reproduces`).
  - `docs/_validate.py washington1916`: `pass` (95 tokens, 16 types, `es-modern` score −2.101 per letter; random keys mean −5.889, z 6.8, p 0.005; shuffled refit mean −3.440, max −3.286, z 9.6; annealer power −2.101).

## Credit and AI disclosure

Key recovery, transcription, decryption, reading and translation: akmathes (Allen Matheson), PR #1893 and issue #1885,
10–12 December 2026, made with Anthropic Claude and OpenAI ChatGPT/Codex under his direction. The split into this folder
and the reading review: an AI agent (Claude) for the maintainers, 17 December 2026. No person has checked the reading
against the image. Facsimile: FAPECFT via the University of New Mexico.

## Readings on ww1ciphers.com, from George Lasry's requests of 2 January 2027

His records are copied into [ww1ciphers_lasry.md](ww1ciphers_lasry.md) with their credit lines. Measure: `research/ww1ciphers_lasry_2027-01-02/measure27.py`.

- [Ciudad Juárez to Venustiano Carranza, Mexico City, 5 May 1916](https://www.ww1ciphers.com/m/4522). 94% of the words of his text stand without brackets. Our own key on our own transcription gives 81% letter for letter. State kept: no higher state by our count.
