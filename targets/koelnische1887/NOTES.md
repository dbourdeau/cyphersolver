# H. D. 4.: eight enciphered love notices in Kölnische Zeitung, 19 July to 11 August 1887

Status: already solved (first published online by Malcolm Werchota / Werchota.ai on 22 December 2026; independently re-solved on 29 December 2026): all eight notices are read. Two have no hole (22 and 23 July). The other six are read by the floor for short texts (README Conventions: under 40 cipher words, at most 2 holes): 20 and 28 July with 1 hole each, and 19, 26, 30 July and 11 August with 2 holes each. The project owner decided on 29 December 2026 to apply the floor to these last four; no letter and no count changed. Together: 107 cipher words in one key. From the scan alone, 97 of 107 words (90.7%) are exactly what the key gives. With the five stroke-constrained doubtful signs read in context (`Mein[e]`, `Wird[s]`, `Pa[r]adis`, `Hab[e]`, `Br[i]f`), 102 of 107 (95.3%) are read; including two further single-letter gaps where almost no ink survives (`Erwart[e]`, `Kue[s]e`), 104 of 107 (97.2%). The remaining 3 words have clear print slips (`Wi[e]`, `Kom[t]`, `Nich[t]`). Key state: recovered independently from the ciphertext alone (`first_break: false`; prior published solution by Malcolm Werchota / `werchota-ai/discoveries` found in a retrospective audit after PR #4976 was merged; retention or disposition of this folder is left to the maintainers per #5177 and #5222).

## The notices

All eight stand in the right-hand personal-advertisement column of *Kölnische Zeitung* (page 8, and page 7 on Saturday 23 July), headed `H. D. 4.` in clear Roman type.

| Issue | Page | Cipher words | From the scan alone | With doubtful/gutter signs in context | Clear slips | Read before us |
|---|---|---|---|---|---|---|
| Tuesday 19 July 1887 | 8 | 20 | 18 (90.0%, floor) | 19 (95.0%) | 1 (`Wi[e]`) | yes (Werchota.ai, 22 Dec 2026) |
| Wednesday 20 July 1887 | 8 | 7 | 6 (85.7%, floor) | 7 (100.0%) | 0 | yes (Werchota.ai, 22 Dec 2026) |
| Friday 22 July 1887 | 8 | 20 | 20 (100.0%) | 20 (100.0%) | 0 | yes (Werchota.ai, 22 Dec 2026) |
| Saturday 23 July 1887 | 7 | 12 | 12 (100.0%) | 12 (100.0%) | 0 | yes (Werchota.ai, 22 Dec 2026) |
| Tuesday 26 July 1887 | 8 | 21 | 19 (90.5%, floor) | 20 (95.2%) | 1 (`Kom[t]`) | yes (Werchota.ai, 22 Dec 2026) |
| Thursday 28 July 1887 | 8 | 7 | 6 (85.7%, floor) | 6 (85.7%) | 1 (`Nich[t]`) | yes (Werchota.ai, 22 Dec 2026) |
| Saturday 30 July 1887 | 8 | 11 | 9 (81.8%, floor) | 11 (100.0%) | 0 | yes (Werchota.ai, 22 Dec 2026) |
| Thursday 11 August 1887 | 8 | 9 | 7 (77.8%, floor) | 9 (100.0%) | 0 | yes (Werchota.ai, 22 Dec 2026) |
| All eight | | 107 | 97 (90.7%) | 104 (97.2%) | 3 | |

Clear text inside `{ }` (the heading `H. D. 4.`, day/hour numerals `3`, `4`, `5`, `7`, and clear abbreviated openings/closings such as `Mttw. Fr. Brf. Hrzl.Dnk.`, `Mein Alles. Ewg Dn!`, `Postlagern.`) is left uncounted.

## How the cipher works

Each letter is shifted four places backward in the 25-letter German alphabet treating `i` and `j` as one letter (`a b c d e f g h i/j k l m n o p q r s t u v w x y z`). To decipher, shift every letter four places forward (`key.tsv`, where both `i` and `j` decode to `n`; the writer prints capital `J` for cipher `I` = plain `N` in `Jwaydopa`, `Jeydp`, `Jwyd`, `Jeyd`, reflecting 19th-century German typographic usage). Word division, capitals, punctuation and line-end hyphens are kept. Umlauts are spelled out (`ae`, `oe`, `ue`), and the writer economises on classified-ad line fees with shortened spellings (`Brif`, `Liber`, `Lib`, `Hirfuer`, `Ales`, `Inig`, `Kome`, `Unbestimt`, `Sues`).

A worked line (22 July, opening words, sign by sign):

    W i    H a e i a n    W y d p q i c    V s a e b a g i    P q p    H e n    S a d
    A n    M e i n e r    A c h t u n g    Z w e i f e l n    T u t    M i r    W e h

"An meiner Achtung zweifeln tut mir weh": "To doubt my respect hurts me."

## What was happening

- **The paper.** *Kölnische Zeitung* (1803-1945) was the leading daily newspaper of the Rhineland, widely read across western Germany. Its back-page personal column carried brief coded and abbreviated rendezvous messages, each identified by a heading such as `H. D. 4.`.
- **The correspondence** (German: `reading_<date>.md`; English: `translation_<date>.md`), spanning three and a half weeks in high summer 1887:
  - *19 July*: "My longing is boundless. Let us travel united in solitude, as planned — it must happen!!! I would rather die than lose your love!"
  - *20 July*: "Unexpectedly it will be possible next week; 3 and 5 yes. Write what suits!!! Burning longing! Why still no letter? Most heartfelt kiss!"
  - *22 July*: Thanks for Wednesday and Friday letters; hurt that the other doubted his respect ("I respect you; otherwise I would not strive to win you. Stay fond of me! My all. Forever yours!").
  - *23 July*: "So 3, because the other is uncertain. Long letter ready, but bearer prevented. Sweet love. Forever yours!"
  - *26 July*: "At 3 I am completely prevented, suddenly have things to do. If this arrives too late, you will find a letter at Paradis and poste restante. Will come Thursday [or: then] for an hour."
  - *28 July*: "Is 7 possible? Would not go riding. Otherwise 3 yes. Sweet love!"
  - *30 July*: "Regarding 7, I await an answer. Otherwise 4 yes; I have leave for this. 3 impossible. Most heartfelt kiss, my all!"
  - *11 August*: "Letter 3; everything went well. My best one! Many sweet kisses!!!"
- **Who.** Neither correspondent is identified. The mention of leave (*Urlaub*, 30 July) and riding (*Reiten*, 28 July) suggests a salaried official or officer, though that is an inference.

## Holes and the floor for short texts

| Notice | Cipher words | Holes | Which | Floor used |
|---|---|---|---|---|
| 19 July | 20 | 2 | `Mein[e]`, `Wi[e]` | yes |
| 20 July | 7 | 1 | `Wird[s]` | yes |
| 22 July | 20 | 0 | | no |
| 23 July | 12 | 0 | | no |
| 26 July | 21 | 2 | `Kom[t]`, `Pa[r]adis` | yes |
| 28 July | 7 | 1 | `Nich[t]` | yes |
| 30 July | 11 | 2 | `Erwart[e]`, `Hab[e]` | yes |
| 11 August | 9 | 2 | `Br[i]f`, `Kue[s]e` | yes |

## The key

One uniform shift (+4 to decode) across the 25-letter German alphabet (`i = j`), with no free choices (`derive_key.py` recovers it uniquely from the ciphertext alone). Twenty-two of the 25 alphabet positions occur in the words read without emendation; only cipher `m`, `t`, `u` (plain `q`, `x`, `y`) do not appear in the German text, and their values follow from the rule. The same 25-letter Caesar -4 rule appeared 17 years earlier in an unrelated personal notice in *Echo der Gegenwart* in Aachen (`targets/aachen1870`).

## Slips of the print and doubtful signs

Every departure from the key is listed in `slips.tsv` and marked `[ ]` in the readings. Following the repository's counting rule, every marked word is counted as a hole in `read_share` and `fraction_read` (97 of 107 = 90.7% from the scan alone). Five of the seven marked non-slip gaps retain visible letter strokes limiting the sign to a few shapes (`Haei#`, `Senz#`, `Lw#wzeo`, `Dwx#`, `Xn#b`, bringing the stroke-constrained count to 102 of 107 = 95.3%); two others (`Answnp#`, where only a sliver at the right gutter crease remains, and `Fqa#a`, an uninked one-letter gap with a baseline speck) rely primarily on context and bring the full context count to 104 of 107 (97.2%).

| Notice | Printed | Key gives | Reading | Kind | Detail |
|---|---|---|---|---|---|
| 19 July | `Haei#` | `Mein#` | `Mein[e]` | doubtful sign | final `a`/`o`/`e` curving into right gutter |
| 19 July | `Se` | `Wi` | `Wi[e]` | slip | missing final `a` (`e`) |
| 20 July | `Senz#` | `Wird#` | `Wird[s]` | doubtful sign | final `o`/`a`/`e`/`c` curving into right gutter |
| 26 July | `Fkhb` | `Komf` | `Kom[t]` | slip | `b` printed for `p` |
| 26 July | `Lw#wzeo` | `Pa#adis` | `Pa[r]adis` | doubtful sign | chipped third letter (`n`/`u`/`i`) |
| 28 July | `Jeyd` | `Nich` | `Nich[t]` | slip | missing final `p` (`t`) |
| 30 July | `Answnp#` | `Erwart#` | `Erwart[e]` | doubtful sign | final letter cut off at right gutter |
| 30 July | `Dwx#` | `Hab#` | `Hab[e]` | doubtful sign | final `a`/`o`/`e`/`c` curving into right gutter |
| 11 August | `Xn#b` | `Br#f` | `Br[i]f` | doubtful sign | faded/uninked third letter (`e`/`o`/`c`/`a`) |
| 11 August | `Fqa#a` | `Kue#e` | `Kue[s]e` | doubtful sign | faded/uninked fourth letter |

## How it was found

1. An automated search of Deutsches Zeitungsportal (DDB public Solr API) for shifted common German words across 1840-1918 newspapers found the 22 July 1887 notice on 29 December 2026.
2. Once the 25-letter (`i = j`) Caesar -4 rule was established, a full-year trigram-difference scan of all 350 page-8 issues of *Kölnische Zeitung* for 1887 plus 200 non-page-8 advertisement pages (pages 4, 6, 7, 9, 10) for July-August 1887 uncovered the full eight-notice series (19 July to 11 August 1887).
3. Native-resolution crops from ULB Bonn scans (4940 x 7092 px via `zeitpunkt.nrw`) were transcribed independently by two AI agents, the second completely blind. Every ambiguity (the gutter-curved `o` in `Senzo` on 20 July, the chipped `n` in `Lwnwzeo` on 26 July, the faded letters on 11 August) was settled against the images and recorded in `slips.tsv`.

## Checks

- `derive_key.py --check`: recovers the 25-letter shift +4 uniquely from the ciphertext alone and reproduces `key.tsv`.
- `decode.py --check`: reproduces all eight `decryption_<date>.txt` files and `validation.tsv`, and confirms 97 of 107 words (90.7%) exact from the scan alone, 104 of 107 (97.2%) with doubtful signs in context, and 3 clear print slips.
- `docs/_replay.py koelnische1887 --check`: reproduces with 0 silent differences.
- `docs/_validate.py koelnische1887` (model `de-modern`): see `profile.json` `outcome.validation` (verdict `pass`).
- `docs/_check_reading.py koelnische1887`: checked locally (abbreviated 1887 spellings such as `Brif`, `Hirfuer`, `Ales`, `Inig`, `Sues`, `Unbestimt` explain modern-lexicon misses).

## Transcription doubts

- `Haei#` (19 July), `Senz#` (20 July), `Answnp#` and `Dwx#` (30 July) - read: `Mein[e]`, `Wird[s]`, `Erwart[e]`, `Hab[e]`; checked: image, decode, transcription (two copies, the second blind); the final letter curves into or is lost in the bound-volume right gutter.
- `Lw#wzeo` (26 July), `Xn#b` and `Fqa#a` (11 August) - read: `Pa[r]adis`, `Br[i]f`, `Kue[s]e`; checked: image, decode, transcription (two copies, the second blind); single chipped or uninked letter on the microfilm/scan.
- `Aeiowhfaep` (19 July) - read: `f` (`Einsamkeit`); checked: image, decode, transcription; the right crossbar of `f` is faint in print, and long s does not occur in this Roman-type series.
- `Xaoepv` (22 July) - read: `v` (`Besitz`); checked: image, decode, transcription; slightly foreshortened at the right margin but shows two diagonal strokes meeting at one point (`v`, not `w`).
- `Se` (19 July), `Fkhb` (26 July), `Jeyd` (28 July) - read: as printed (`Wi[e]`, `Kom[t]`, `Nich[t]`); checked: image, decode, transcription; clear print slips on both copies.

## Remaining gaps

- `Mein[e]` (19 July), `Wird[s]` (20 July), `Erwart[e]`, `Hab[e]` (30 July): 4 words - blocker: `needs-physical-access`; final letter curves into or is cut off by the bound-volume gutter on the ULB Bonn scan. Inspecting an unbound copy of the issues would confirm the final printed letters.
- `Pa[r]adis` (26 July), `Br[i]f`, `Kue[s]e` (11 August): 3 words - blocker: `needs-physical-access`; chipped or uninked single letter on the scanned copy. Another physical copy of the issue would confirm the letter.
- `Wi[e]` (19 July), `Kom[t]` (26 July), `Nich[t]` (28 July): 3 words - blocker: `needs-physical-access`; clear print slips on the scan; only the original advertisement slips handed in at the newspaper office (not known to survive) could show whether writer or compositor made the slip.

## Escalation

- [x] siblings: scanned all 350 page-8 issues of *Kölnische Zeitung* for 1887 plus 200 non-page-8 advertisement pages (pages 4, 6, 7, 9, 10) for July-August 1887, and searched 1886-1888 for `H. D. 4.` and series tokens; found these eight notices and nothing further in this cipher.
- [x] clear-pages: no printed solution or editorial comment found.
- [x] known-keys: no prior key needed; recovered from ciphertext alone.
- [x] print: initial repository and web searches on 29 December 2026 missed it; a retrospective audit on 29 December 2026 found the prior online publication by Malcolm Werchota / Werchota.ai (22 December 2026) in `werchota-ai/discoveries`.
- [x] key-rebuild: complete (`derive_key.py`).
- [x] retry: every letter verified by two copies (the second blind) on native 4940 x 7092 px scan crops.

## Prior art

Malcolm Werchota (Werchota.ai) published the first reading of this eight-notice *Kölnische Zeitung* `H. D. 4.` series and its 25-letter (`i = j`) Caesar +4 key on 22 December 2026 — seven days before PR #4976 — at `https://github.com/werchota-ai/discoveries/tree/main/cipher-ads-cologne-1887` and `https://portal.werchota.ai/koeln-1887/`. Our initial 29 December 2026 search across this repository's targets, issues, pull requests and the web missed that repository; the overlap was identified during a retrospective audit after PR #4976 was merged. Our solution was carried out independently from the scans, but Werchota.ai was first (`outcome.first_break: false`, `outcome.class: "already solved"`). Consistent with the maintainers' handling of prior Werchota.ai publications in #5177 and #5222, we leave retention or disposition of this already-merged folder to the maintainers.

## Sources and licence

`sources.tsv` lists the Deutsches Zeitungsportal item URLs, `zeitpunkt.nrw` IIIF native crop URLs (Universitäts- und Landesbibliothek Bonn), and SHA-256 hashes of every raw crop and ALTO XML. All eight issues are from July-August 1887 (out of copyright; openly accessible without an account through Deutsches Zeitungsportal and zeit.punkt NRW under Public Domain Mark 1.0 / German public-domain digitization rules). No image is committed to this folder.

## Files

For each notice (`<date>` = 1887-07-19, 1887-07-20, 1887-07-22, 1887-07-23, 1887-07-26, 1887-07-28, 1887-07-30, 1887-08-11): `transcription_<date>.txt`, `decryption_<date>.txt`, `reading_<date>.md`, `translation_<date>.md`. For all: `key.tsv`, `slips.tsv`, `sources.tsv`, `derive_key.py`, `decode.py`, `replay.py`, `replay.tsv`, `replay.json`, `validation.tsv`, `NOTES.md`, `profile.json`, `SHA256SUMS.txt`.

## Credit

- **Malcolm Werchota (Werchota.ai), 22 December 2026:** first published solution of all eight `H. D. 4.` notices and the 25-letter (`i = j`) Caesar +4 key (`https://github.com/werchota-ai/discoveries/tree/main/cipher-ads-cologne-1887`, `https://portal.werchota.ai/koeln-1887/`).
- **Andrew Beling, with AI agents, 29 December 2026:** independent discovery of the eight notices, native-scan transcriptions, blind second transcriptions, ciphertext-only key recovery, readings, translations and verification. No person has compared the letters with the scans yet.
