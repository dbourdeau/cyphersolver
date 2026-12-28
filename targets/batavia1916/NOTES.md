# Het Nieuws van den Dag voor Nederlandsch-Indië (Batavia), 20 September 1916: private Caesar+2 notice (ad no. 11828)

Status: read (9 of 9 cipher words, 100%); key recovered from ciphertext-only.

## Provenance and visual inspection
- Printed in *Het Nieuws van den Dag voor Nederlandsch-Indië* (Batavia, Dutch East Indies), No. 220, 21e Jaargang, Wednesday 20 September 1916, page 4, column 1, advertisement order number `11828` (KB Delpher `ddd:010169219:mpeg21:a0048`; native page scan `ddd:010169219:mpeg21:p004:image`, 3542×5315 px, crop box `x=53..984, y=3085..3545`).
- Set in bold letter-spaced sans-serif display type between thick black horizontal bars, immediately below family thank-you notices and Dr. G. W. Kiewiet de Jonge's absence notice and above a Weltevreden auction advertisement (*Telefoon No. 1498*). Em-dashes (`—`) separate every word.
- Transcribed blind from the full-size KB scan in two worker passes and a further internal blind pass (its file is not in the repository) before comparing files: 100% character-for-character agreement (KB OCR had split `oa` as `o a`).

## Cipher system and proof
- Uniform 26-letter Caesar shift +2 (`P -> (P + 2) mod 26`, decryption `C -> (C - 2) mod 26`), writing the Dutch digraph `ij` as `y` (enciphered as `a` in all six occurrences: `vyfentachtig`, `By`, `my`, `zyn`, `wy`, `vry`). The closing French farewell `Adieu!` and the newspaper's receipt number `11828` stand in clear.
- For a fixed one-parameter Caesar shift, the reading itself is the proof: shifting all 44 cipher letters back by 2 places yields nine consecutive grammatical Dutch words with zero mended letters (`Telefoon — zestien — vijfentachtig. Bij — mij — thuis — zijn wij — vrij — Adieu!`).
- Historical check on `zestien vijfentachtig` (`1685`): four-digit Weltevreden telephone numbers in this range were active in autumn 1916; the same newspaper prints `Tel. 1685 Welt.` forty days later on 30 October 1916 (p. 8, `ddd:010169253:mpeg21:a0079`).

## Transcription doubts
- none: every letter and em-dash is crisp display type on the 3542×5315 KB page image (`ddd:010169219:mpeg21:p004:image`), with 0 discrepancies across three blind visual transcriptions; checked: image, decode.

## Remaining gaps
- none in the cipher text (9 of 9 cipher words read verbatim under Caesar -2, 0 holes).
- Sender and addressee identities and which Batavia/Weltevreden exchange was meant - blocker: no-key-material; the notice is anonymous and gives only the spoken 4-digit number `1685`.

## Escalation
- [x] siblings: searched *Het Nieuws van den Dag voor Nederlandsch-Indië* (`ppn=045114242`, 1915–1917) across all 25 non-trivial Caesar shifts of common Dutch rendezvous words (`telefoon`, `antwoord`, `morgen`, `thuis`, `avond`, `schrijf`, plus short +2 tokens `xta`, `vjwku`, `bap`, `mqo`, `dtkgh`) and all 1910–1925 Indies newspapers in Delpher; 0 sibling cipher notices found.
- [n/a] clear-pages: standalone newspaper classified notice; no archival dossier or clear draft exists.
- [n/a] known-keys: zero-free-parameter Caesar shift +2 reads all 9 cipher words completely.
- [x] print: searched 21-day post-publication window (20 Sept – 11 Oct 1916 in `ppn=045114242` and to 31 Oct 1916 across all KB Delpher newspapers) for reprints, answers, or reader solutions (`Vgnghqqp`, `bguvkgp`, `vjwku`, `vijfentachtig`, `11828`, `geheimschrift`, `cijferschrift`, `oplossing`, `ontcijfer*`), plus Cyphersolver, Klaus Schmeh's blogs (`scienceblogs.de`, `cipherbrain.de`), Cryptiana, Zenodo, and Google Books; 0 prior solutions found.
- [n/a] key-rebuild: full 26-letter shift rule is completely determined with no open cells.
- [x] retry: re-checked all 44 letters and 7 em-dashes at 3× native magnification; compared again with the KB page image at the review of PR #4538; 0 doubtful glyphs or repairs.

## Files
- `transcription.txt`, `key.tsv`, `decryption.txt`, `reading.md`, `translation.md`, `replay.py`, `PRIOR_ART.md`, `profile.json`, `SHA256SUMS.txt`.

## AI disclosure
- Located, transcribed from KB Delpher page images, solved, and packaged by AI agents (Google Gemini 4 Neon worker; internal blind review and package corrections by Google Gemini 4 Carbon). All model checks are internal; no person has reviewed this target; an AI review for the maintainers (PR #4538) compared the 44 letters with the page image.
- Human review: pending (Craig Vander Galien has not yet reviewed these scans).
