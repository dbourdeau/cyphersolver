# Meine Marie: three enciphered love notices in Teplitz-Schönauer Anzeiger, January to February 1886

Status: read in part (29 Dec 2026): all three notices are connected German prose and verse in one key, with 110 of 132 cipher words (`83.3%`) exact from the scan alone (`113/132 = 85.6%` ignoring word-spacing slips; `620/631 = 98.3%` of cipher letters exact). Twenty-two words carry clear print/compositor slips, dialect spellings, or spacing slips (all listed in `slips.tsv` and counted strictly as holes), keeping all three notices below the 95% full-read bar. Key state: recovered from the ciphertext alone. No earlier reading was found.

## The notices

All three appear in the personal-advertisement columns of *Teplitz-Schönauer Anzeiger* (Teplitz-Schönau, Bohemia, today Teplice, Czech Republic), set in crisp Roman (Antiqua) type (distinct from the Fraktur type of surrounding notices). Clear text inside `{ }` (the single Arabic numeral `{9}` on 3 February) is left uncounted.

| Issue | Page | Column | Heading / Signature | Cipher words | Exact from scan alone | Print/spacing slips | Read before us |
|---|---|---|---|---|---|---|---|
| Wednesday 6 January 1886 | 12 | 2 | `Yquzq Ymduq` (`Meine Marie`) / `X.` (`L.`) | 27 | 23 (85.2%) | 4 | no |
| Saturday 30 January 1886 | 16 | 3 | `Mzsqnqfqfq Ymduq` (`Angebetete Marie`) / `X.` (`L.`) | 36 | 29 (80.6%) | 7 | no |
| Wednesday 3 February 1886 | 10 | 2 | `X.` (`L.`) / `ymduq` (`marie`) | 69 | 58 (84.1%) | 11 | no |
| All three | | | | 132 | 110 (83.3%) | 22 | |

## How the cipher works

Each letter of the standard 26-letter alphabet (`a` to `z`) is shifted 12 places forward to encipher (`a -> m, b -> n, ..., n -> z, o -> a, ..., z -> l`), and 12 places backward (equivalently +14 mod 26) to decipher (`key.tsv`). Word division, capitalization of headings and sentence starts, and punctuation are preserved. Umlauts in the 3 February notice are spelled out (`ae` in `naechtigen`, `raeumen`, `traeumen`), while `vergiszt` on 30 January uses standard 19th-century German `sz` for `ß`. On 3 February, the newspaper compositor repeatedly misread the writer's handwritten cipher `x` (plain `l`) as an ampersand `&` (four times: `&meeqz` twice, `&uqnqz`, `eot&uyyqz`) and handwritten `t` (plain `h`) as `l` or capital `A`.

A worked line (6 January 1886, opening words, sign by sign):

    Y q u z q   Y m d u q   q u z   r g d o t n m d q d   e f d y   t m f   g z e q d q
    M e i n e   M a r i e   e i n   f u r c h b a r e r   s t r m   h a t   u n s e r e

"Meine Marie — ein furch[t]barer St[u]rm hat unsere [Liebe...]": "My Marie — a terrible storm has [tried to unleash] our [love...]"

## What was happening

- **The paper.** *Teplitz-Schönauer Anzeiger* (1861–1945) was the principal local newspaper of the Bohemian spa twin-town of Teplitz-Schönau (Teplice). Its back-page classifieds carried personal messages among residents and spa visitors.
- **The correspondence** (German: `reading_<date>.md`; English: `translation_<date>.md`), spanning four weeks in January–February 1886:
  - *6 January* (`L.` to `Marie`): writes that a terrible storm has tried to tear their love apart, vows that it will not succeed and he is holding out bravely, and asks her to stay faithful to her `L.`.
  - *30 January* (`L.` to `Marie`): thanks his "adored Marie" (*Angebetete Marie*) for the few hours he was allowed to spend with her on Thursday (28 January), which made him once more "the happiest of mortals, for where love unites with love, the heart forgets the wicked foe".
  - *3 February* (`Marie` to `L.`): replies by enciphering all four stanzas of Friedrich Spielhagen's poem *"Am Tage die Sonne"* (published in his 1869 novel *Hammer und Amboß*), signing `marie` and setting their next rendezvous for the following evening: *"Donnerstag 9 Uhr aben[d] Kurgarten"* (Thursday 4 February 1886, 9 p.m., in the Teplitz spa park).
- **Who.** Neither `Marie` nor `L.` is identified.

## The key

One uniform Caesar shift (+12 to encipher, -12 / +14 to decipher) over the standard 26-letter alphabet (`a` to `z`) with no free choices (`derive_key.py` recovers it uniquely from the ciphertext alone, scoring `-2.2275` vs runner-up `-5.1359` on the `de-modern` order-4 character LM). Twenty-two of the 26 letters occur in unemended cipher words; cipher `c`, `j`, `k`, `v` (plain `q`, `x`, `y`, `j`) do not occur in the German text and follow from the shift rule.

## Slips of the print

Every departure from `key.tsv` (19 single- or two-letter compositor/writer/dialect slips plus 3 word-spacing slips) is listed in `slips.tsv` and marked `[ ]` in the readings. Following the repository's counting rule, every marked word counts as a hole in `read_share` and `fraction_read` (110 of 132 = `83.3%` exact from the scan alone; `620` of `631` cipher letters = `98.3%` exact).

| Notice | Printed | Key gives | Reading | Detail |
|---|---|---|---|---|
| 6 January | `rgdotnmdqd` | `furchbarer` | `furch[t]barer` | omitted `f` (`t`) |
| 6 January | `efdy` | `strm` | `st[u]rm` | omitted `g` (`u`) |
| 6 January | `eax` | `sol` | `so[ll]` | single `x` (`l`) |
| 6 January | `fdgg` | `truu` | `tr[e]u` | `g` (`u`) for `q` (`e`) |
| 30 January | `sxuwxuotefqz` | `gliklichsten` | `gl[üc]klichsten` | `u` (`i`) for `ü` and omitted `o` (`c`) |
| 30 January | `pgd` | `dur` | `d[e]r` | `g` (`u`) for `q` (`e`) |
| 30 January | `efqdxuotqd` | `sterlicher` | `ster[b]liche[n]` | omitted `n` (`b`) and `d` (`r`) for `z` (`n`) |
| 30 January | `xuqmq` | `lieae` | `lie[b]e` | `m` (`a`) for `n` (`b`) |
| 30 January | `xuqm` | `liea` | `lie[be]` | `m` (`a`) for `n` (`b`), omitted `q` (`e`) |
| 30 January | `nqeqz` | `besen` | `b[ö]sen` | unrounded spelling `e` (`q`) for `ö` |
| 30 January | `fdquqd` | `treier` | `tre[u]er` | unrounded spelling `i` (`u`) for `u` (`g`) |
| 3 February | `ialx` | `wozl` | `wo[h]l` | `l` (`z`) for handwritten `t` (`h`) |
| 3 February | `Amf` | `Oat` | `[h]at` | `A` (`O`) for handwritten `t` (`h`) |
| 3 February | `uotxuqnq` | `ichliebe` | `[ich-liebe]` | two words printed without space |
| 3 February | `zmqolfusqz` | `naecztigen` | `naec[h]tigen` | `l` (`z`) for handwritten `t` (`h`) across doubled hyphen `zmq- / -olfusqz` |
| 3 February | `&meeqz` (x2), `&uqnqz`, `eot&uyyqz` | `&assen`, `&ieben`, `sch&immen` | `[l]assen`, `[l]ieben`, `sch[l]immen` | `&` set four times for handwritten cipher `x` (`l`) |
| 3 February | `mnqz` | `aben` | `aben[d]` | omitted final `p` (`d`) |
| 3 February | `wgds`, `mdfqz` | `kurg`, `arten` | `[kurg]`, `[arten]` | stray compositor space splitting `kurgarten` |

## How it was found

1. A full-text search of Austrian Newspapers Online (ANNO, Österreichische Nationalbibliothek) for shifted German personal-column words across 1860–1918 located the 6 January and 30 January 1886 notices on 29 December 2026.
2. Exhaustive Shift +12 searches across *Teplitz-Schönauer Anzeiger* (1883–1890) and all ANNO titles (1885–1887) located the 3 February 1886 reply from Marie and nothing further in this key.
3. Full-resolution native ÖNB page scans (`~3080 x 4480` px) were downloaded for all three notices and verified with a separate blind AI check (a second blind AI transcription given only the three image crops, with no key, plaintext, or first copy). Every single character agreed across both transcriptions.

## Checks

- `derive_key.py --check`: recovers the 26-letter shift +14 (-12) uniquely from the ciphertext alone (`-2.2275` vs runner-up `-5.1359`) and reproduces `key.tsv`.
- `decode.py --check`: reproduces all three `decryption_<date>.txt` files and `validation.tsv`, and confirms 110 of 132 words (`83.3%`) exact from the scan alone with 22 clear slips listed in `slips.tsv`.
- `docs/_replay.py teplitz1886 --check`: reproduces with 0 silent differences (`113/132` words `85.6%` when spacing-only marks fold, `620/631` cipher letters `98.3%`, `0` polyphony).
- `docs/_validate.py teplitz1886` (model `de-modern`): verdict `pass` (631 tokens, 22 types, score `-2.227`, random keys `z = 7.9`, shuffled refit `z = 26.4`; see `profile.json` `outcome.validation`).
- `docs/_check_reading.py teplitz1886`, `docs/_check_profile.py teplitz1886`, `docs/_check_terms.py teplitz1886`, `docs/_check_writeup.py --gate`: checked locally.

## Transcription doubts

- `hqdnduzsqz` (30 January, line 2) - read: initial `h` (`verbringen`); checked: image, decode, second blind AI transcription; upper tip of the `h` ascender is slightly chipped, leaving an unmistakable stem above x-height.
- `fdquqd` (30 January, line 7) - read: one word (`tre[u]er`); checked: image, decode, second blind AI transcription; a loose justification gap of about half a word space pushes the final `d` flush to the right margin.
- `zmq- / -olfusqz` (3 February, lines 3–4) - read: `zmqolfusqz` (`naec[h]tigen`); checked: image, decode, second blind AI transcription; both a trailing hyphen on line 3 and a leading hyphen on line 4 are printed, and the third letter of line 4 is unmistakably lowercase Antiqua `l` (no crossbar, full ascender height), not `t`.
- `wgds mdfqz` (3 February, line 14) - read: two spaced tokens `[kurg] [arten]` (`Kurgarten`); checked: image, decode, second blind AI transcription; printed with a clear word space splitting the compound.

## Remaining gaps

- 22 print, dialect, and spacing slips listed in `slips.tsv` across the three notices (4 on 6 January, 7 on 30 January, 11 on 3 February) - blocker: needs-physical-access; all are clearly printed as transcribed on the crisp native ÖNB scans. Only the original handwritten advertisement slips handed in at the *Teplitz-Schönauer Anzeiger* office (not known to survive) could distinguish writer slips from compositor misreadings (especially `&` for handwritten `x`, and `l`/`A` for handwritten `t`).

## Escalation

- [x] siblings: searched *Teplitz-Schönauer Anzeiger* across 1883–1890 (and all ANNO titles 1885–1887) for Shift +12 words; found these three notices and nothing further in this key.
- [x] clear-pages: no printed solution or editorial comment found.
- [x] known-keys: no prior key needed; recovered from ciphertext alone.
- [x] print: web searches and repository checks on 29 December 2026 found no prior mention or reading of this 1886 series (distinct from the unrelated December 1884 notice mentioned in issue #3456).
- [x] key-rebuild: complete (`derive_key.py`).
- [x] retry: every letter verified on native `~3080 x 4480` px ÖNB scans by two transcriptions, the second completely blind.

## Prior art

No earlier reading found in this repository (targets, issues, pull requests) or web searches on 29 December 2026.

## Provenance and licence

Scans: Österreichische Nationalbibliothek, ANNO (`anno.onb.ac.at`, public domain 1886 newspaper issues; exact page URLs and SHA-256 hashes in `sources.tsv`; no scan images committed). Transcriptions, key, scripts, readings, notes and translations by Andrew Beling (ajbeling), with AI agents, CC BY 4.0. No person has compared the transcriptions with the scans yet.
