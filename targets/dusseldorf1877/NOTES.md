# Isabella: four enciphered love notices in Düsseldorfer Volksblatt, 2 to 11 November 1877

Status: read in part (29 Dec 2026): 2 November and 11 November are read; 4 November and 5 November are read in part because of right-margin gutter clipping in the bound volume and print slips. Together: 67 cipher words in one key. From the scan alone, 56 of 67 words (83.6%) are exactly what the key gives; with two gutter-edge doubtful signs read in context (`lie[b]`, `fleiszi[g]`), 58 of 67 (86.6%). The remaining 9 holes are 5 clear print slips and 4 line-end words physically lost in the binding gutter of 4 November. Key state: recovered from the ciphertext alone. No earlier reading was found.

## The notices

All four stand at the foot of the advertisement page (page 4) of *Düsseldorfer Volksblatt*, set entirely in lower-case Antiqua (roman) type with a bold first line.

| Issue | Place | Cipher words | From the scan alone | With doubtful gutter signs in context | Print slips / gutter cut-offs | Read before us |
|---|---|---|---|---|---|---|
| Friday 2 November 1877 | p. 4, col. 3, foot | 7 | 6 (85.7%, floor) | 6 (85.7%) | 1 slip | no |
| Sunday 4 November 1877 | p. 4, col. 4, foot | 29 | 23 (79.3%) | 24 (82.8%) | 1 slip + 4 gutter cut-offs | no |
| Monday 5 November 1877 | p. 4, col. 4, foot | 11 | 8 (72.7%) | 9 (81.8%) | 2 slips | no |
| Sunday 11 November 1877 | p. 4, col. 4, foot | 20 | 19 (95.0%) | 19 (95.0%) | 1 slip | no |
| All four | | 67 | 56 (83.6%) | 58 (86.6%) | 5 slips + 4 gutter cut-offs | |

## How the cipher works

Each letter is shifted six places forward in the 26-letter alphabet `a..z` (plain `u` wraps around to `a`, so German `ü` shifts to `ä`, keeping its umlaut dots: `nähyin` = *hübsch*, `yäyfky` = *süszes*, `buxähkx` = *vorüber*, `xäiqz` = *rückt*). To decipher, shift every letter six places backward, and map `ä` to `ü` (`key.tsv`). Everything is set in lower case; word division and punctuation are kept. Plain `ß` is written `sz` (`yf`).

A worked line (11 November, lines 3-5, sign by sign):

    o s s k x    t g k n k x    x ä i q z    j g y    f o k r    a t y k x k x    y k n t y a i n z
    i m m e r    n a e h e r    r ü c k t    d a s    z i e l    u n s e r e r    s e h n s u c h t

"immer naeher rückt das ziel unserer sehnsucht": "ever nearer draws the goal of our longing."

## What was happening

- **The paper.** *Düsseldorfer Volksblatt* was a daily newspaper published in Düsseldorf. These four notices appeared at the very foot of page 4 between Friday 2 November and Sunday 11 November 1877, standing out in lower-case Roman type against the surrounding Fraktur advertisements.
- **The notices** (German: `reading_<date>.md`; English: `translation_<date>.md`):
  - *2 November* (Friday): "To Isabella! Heartfelt greeting; nice, isn't it?" — introducing the cipher to Isabella.
  - *4 November* (Sunday): "My sweet love! Mother is not going to R[...]; so come to church [this] afternoon, and after kr[...] with mother to your love, [who will] receive [you] with a heartfelt kiss."
  - *5 November* (Monday): "My heart's child. A heartfelt kiss; go walking regularly and be very sweet!"
  - *11 November* (Sunday): "My sweet child! Heartfelt, tender kiss from your love. One week gone by. Ever nearer draws the goal of our longing. Until tomorrow."
- **Who.** Only the recipient's first name, "Isabella" (`oyghkrrg`, 2 November), appears; the writer is unnamed.

## The key

One uniform shift (-6 to decode) over `a..z`, with umlauted `u` (`ü`) shifting identically to umlauted `a` (`ä`), with no free choices (`derive_key.py` recovers it uniquely from the ciphertext alone). Twenty-three of the 27 entries occur in words needing no correction; absent cipher letters (`d`, `e`, `p`, `w`) follow directly from the cyclic rule.

## Slips of the print and gutter cut-offs

Every departure from the key is listed in `slips.tsv` and marked `[ ]` in the readings. Several slips are easy visual confusions in handwriting (`g` for `q` twice: `gayf` for `qayf` = *kusz* and `goxink` for `qoxink` = *kirche*; `l` for `n` in `nkxfroilkt`; `t` for `f` in `nkxtroinkt`; `g` for `k` in `yvgfoxgt`). On 4 November and 5 November the column sits against the right edge of the bound volume, clipping five line-end words on 4 November (`rok#`, `x#`, `qx#`, `jk#`, `c#`) and one final letter on 5 November.

One more departure is in the print of 11 November: `yayfky` stands without the dots of `ä` (4 November has `yäyfky`), so the key gives *suszes* for *süszes*. It is counted as read, as a missing pair of dots. Counted as a hole, 11 November has 18 of 20 words, still read by the floor for short texts, and the series 55 of 67 (82.1%).

## How it was found

1. An automated search of Deutsches Zeitungsportal (DDB public Solr API) for shifted common German words across 1840-1918 newspapers flagged the 4 November 1877 notice via Caesar +6 tokens (`skot`, `toinz`, `tginsozzgm`) on 29 December 2026.
2. A trigram-difference scan of 162 consecutive advertisement pages of *Düsseldorfer Volksblatt* (15 September 1877 to 31 January 1878, page 4, plus all November 1877 page 3) recovered the 2, 4, 5 and 11 November notices.
3. Native-resolution crops from ULB Düsseldorf scans (3959 x 5589 px via `zeitpunkt.nrw`) were transcribed independently by two AI agents, the second completely blind. Every letter and gutter clip was verified on the crops.

## Checks

- `derive_key.py --check`: recovers the Caesar +6 shift (`ä -> ü`) uniquely from the ciphertext alone and reproduces `key.tsv`.
- `decode.py --check`: reproduces all four `decryption_<date>.txt` files and `validation.tsv`, and confirms 56 of 67 words (83.6%) exact from the scan alone, 58 of 67 (86.6%) with two gutter-edge doubtful signs in context, and 9 remaining print-slip or gutter holes.
- `docs/_replay.py dusseldorf1877 --check`: reproduces with 0 silent differences.
- `docs/_validate.py dusseldorf1877` (model `de-modern`): see `profile.json` `outcome.validation` (verdict `pass`).
- `docs/_check_reading.py dusseldorf1877`: checked locally (`süszes`, `suszes`, `grusz`, `kuszvon`, `naeher` and the four gutter-clipped words explain modern-lexicon misses).

## Transcription doubts

- `oyghkrrg` (2 November) - read: `r` for the seventh letter (`isabella`); checked: image, decode, transcription; the blind copy noted a worn upper-right arm on the second `r`, matching the preceding `r`.
- `rok#` (4 November), `lrkoyfo#` (5 November) - read: `lie[b]`, `fleiszi[g]`; checked: image, decode, transcription (two copies, the second blind); the final letter curves into the right binding gutter.
- `x#`, `qx#`, `jk#`, `c#` (4 November) - read: `r[#]`, `kr[#]`, `de[#]`, `w[#]`; checked: image, decode, transcription (two copies plus 5x gutter zoom); physically cut off in the bound-volume gutter (`c#` shows a curved x-height left stroke at the crease after `ksvlgtmkt`).
- `nkxfroilkt` (2 November), `goxink` (4 November), `gayf` and `yvgfoxgt` (5 November), `nkxtroinkt` (11 November) - read: as printed with marked corrections; checked: image, decode, transcription; clear print slips on both copies (the final `k` of `goxink` is visible on the scan).

## Remaining gaps

- `r[#]`, `kr[#]`, `de[#]`, `w[#]` and `lie[b]` (4 November), `fleiszi[g]` (5 November): 6 words - blocker: `needs-physical-access`; clipped or curved into the right binding gutter on the ULB Düsseldorf bound-volume scan. An unbound physical copy of the 4 and 5 November 1877 issues would recover the missing line-end letters.
- `herzlic[h]en` (2 November), `[k]irche` (4 November), `[k]usz`, `spazir[e]n` (5 November), `her[z]lichen` (11 November): 5 words - blocker: `needs-physical-access`; clear slips of the print; only the original advertisement slips submitted to the newspaper office (not known to survive) could show what was written.

## Escalation

- [x] siblings: scanned 162 pages of *Düsseldorfer Volksblatt* (15 September 1877 to 31 January 1878, page 4, and all November 1877 page 3) for Caesar +6 notices; all four notices of this correspondence are included here.
- [x] clear-pages: no printed solution or editorial comment found in the scanned issues.
- [x] known-keys: no prior key needed; recovered from ciphertext alone.
- [x] print: web searches and repository checks found no prior mention or reading of these notices.
- [x] key-rebuild: complete (`derive_key.py`).
- [x] retry: every letter verified by two copies (the second blind) on native 3959 x 5589 px scan crops.

## Prior art

Searches of 29 December 2026 across this repository's targets, open and closed issues, and pull requests, and web searches for *Düsseldorfer Volksblatt*, `tginsozzgm`, `toinz` and `oyghkrrg` returned no prior reading.

## Sources and licence

`sources.tsv` lists the Deutsches Zeitungsportal item URLs, `zeitpunkt.nrw` IIIF native crop URLs (Universitäts- und Landesbibliothek Düsseldorf), and SHA-256 hashes of every raw crop and ALTO XML. All four issues are from November 1877 (out of copyright; openly accessible without an account through Deutsches Zeitungsportal and zeit.punkt NRW under Public Domain Mark 1.0 / German public-domain digitization rules). No image is committed to this folder.

## Files

For each notice (`<date>` = 1877-11-02, 1877-11-04, 1877-11-05, 1877-11-11): `transcription_<date>.txt`, `decryption_<date>.txt`, `reading_<date>.md`, `translation_<date>.md`. For all: `key.tsv`, `slips.tsv`, `sources.tsv`, `derive_key.py`, `decode.py`, `replay.py`, `replay.tsv`, `replay.json`, `validation.tsv`, `NOTES.md`, `profile.json`, `SHA256SUMS.txt`.

## Credit

Andrew Beling, with AI agents, 29 December 2026: discovery of all four notices, native-scan transcriptions, blind second transcriptions, ciphertext-only key recovery, readings, translations and verification. No person has compared the letters with the scans yet.
