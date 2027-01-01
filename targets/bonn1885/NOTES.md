# Mother is satisfied: enciphered personal notice in Bonner Zeitung, 17 August 1885

Status: read in part (29 Dec 2026). One notice, 31 cipher words, 167 cipher letters. From the native scan alone, 28 of 31 cipher words (90.3%) — and 164 of 167 cipher letters (98.2%) — are exactly what the key gives; the remaining three words each contain a single clear hot-metal Fraktur typesetting slip (`slips.tsv`). Key state: recovered from the ciphertext alone. No earlier reading was found.

Class since 1 Jan 2027: **read (at least 75% of the cipher words)**, by the thresholds of README Conventions; the counts are unchanged. Lines that cite the 95% bar are older.

## The notice

| Issue | Place | Type | Words | Exact from the scan alone | Holes | Read before us |
|---|---|---|---|---|---|---|
| Monday 17 August 1885 | p. 4, column 2 (below *Ad. Kaeuffer Kaffee*) | Fraktur, 7 lines | 31 | 28 (90.3%) | 3 | no |

## How the cipher works

The notice uses a **25-letter German Atbash (reversed alphabet)** omitting `j` (`a b c d e f g h i k l m n o p q r s t u v w x y z` paired with `z y x w v u t s r q p o n m l k i h g f e d c b a`, leaving `n` fixed as the central letter: `a <-> z`, ..., `p <-> l`, `o <-> m`, `n <-> n`). Word division, punctuation, sentence-initial capitals, and line-end hyphens are kept. Two German typographic conventions carry directly into the ciphertext:

- **Umlaut preservation:** plain `u` maps to cipher `f`, so plain `ü` is printed as cipher `f` with two umlaut ticks (`f̈`) in `tpf̈xq-prxs` (*glücklich*) and `tif̈hav` (*grüsze*).
- **Fraktur long-s (`ſ`) and round-s (`s`):** the typesetter used standard Fraktur positional rules for cipher `s` (which represents plain `h`), printing long-s `ſ` initially and medially (`tpvrxſdmſp`, `hxſivryvn`, `yvavrxſnfnt`, `hgvſg`, `ſvioznn`) and round-s `s` finally (`prxs.`, `Rxs`). Plain `ß` is written `sz` (`ofha` = *musz*, `tif̈hav` = *grüsze*).

A worked line (opening five words, sign by sign):

    O f g g v i   r h g   a f u i r v w v n   f n w   t p f̈ x q p r x s
    M u t t e r   i s t   z u f r i e d e n   u n d   g l ü c k l i c h

"Mutter ist zufrieden und glücklich": "Mother is satisfied and happy."

## What was happening

- **The paper.** *Bonner Zeitung* (1850-1891) was a liberal daily newspaper published in Bonn (Prussian Rhine Province). The notice stands in the classified advertisements on page 4 of Monday 17 August 1885, directly between advertisements for coffee (*Ad. Kaeuffer, Markt 16*) and preserving jars (*P. H. Schmitz, Meckenheimerstraße 10a*).
- **The notice** (German: `reading_1885-08-17.md`; English: `translation_1885-08-17.md`). Signed "Immer dein Hermann" (*Always your Hermann*), the writer reassures his correspondent that "Mother is satisfied and happy", adds that he must nevertheless write a letter immediately, and instructs the recipient to collect mail from Monday onward poste restante under the mark `Z. A.` ("Everything further is in it. A thousand greetings.").
- **Who.** The sender signs himself `Hermann`; the recipient is not named.

## The key

One reciprocal reversed-alphabet rule over the 25-letter German alphabet without `j` (`derive_key.py` recovers it uniquely from the ciphertext alone out of all 25- and 26-letter forward shifts and reversed slides using the repository's general `de-modern` order-4 character language model). Among the 167 cipher letters, 25 distinct case-folded cipher glyphs occur (23 base letters plus `ſ` as the positional allograph of `s` and `f̈` for `ü`): cipher `c` and `k` (corresponding to plain `x` and `q`) do not occur, and cipher `e` (plain `v`) occurs only uppercase (`E` = `V` in `Emn`). All three follow directly from the reciprocal 25-letter Atbash rule.

## Slips of the print

Three single-letter Fraktur typesetting slips are recorded in `slips.tsv` and marked with `[ ]` in `reading_1885-08-17.md`:

- `bmumig` -> `[s]ofort` (line 3) and `lmbgpztvinw` -> `po[s]tlagernd` (line 4): Fraktur `b` set in place of `h` (plain `s`). In 19th-century Kurrent handwriting, rapid `h` and `b` are easily confused by a compositor setting unfamiliar cipher strings. The same compositor set `h` correctly in `rhg`, `ofha`, `hxſivryvn`, `Zppvh`, `hgvſg`, `Gzfhvnw`, and `tif̈hav`.
- `avrgviv` -> `[w]eitere` (line 5): initial Fraktur `a` set in place of `d` (plain `w`, which is set correctly in `tpvrxſdmſp`).

## How it was found

1. An automated search of the Deutsches Zeitungsportal full-text index (Deutsche Digitale Bibliothek public Solr API) for 25-letter Atbash German personal-column words across 1840-1918 newspapers located this notice on 29 December 2026.
2. A full-text scan of 250 advertisement pages (pages 3-4) of *Bonner Zeitung* from June through November 1885, plus a 1883-1888 full-paper Atbash search and an 1884-1886 all-newspaper search, found no other notice in this series.
3. The native-resolution scan crop (from a 2783 x 4000 px ULB Bonn scan via `zeitpunkt.nrw`) was transcribed independently by two AI agents, the second working completely blind (no key, no plaintext, no first copy), and every borderline Fraktur glyph was checked at 3x magnification.

## Checks

- `derive_key.py --check`: recovers 25-letter Atbash (`i=j`, `n=n`) uniquely from the ciphertext alone and reproduces `key.tsv`.
- `decode.py --check`: reproduces `decryption_1885-08-17.txt` and `validation.tsv` and confirms 28 of 31 words (90.3%) exact from the scan alone, with all 3 slips matched in `slips.tsv`.
- `docs/_replay.py bonn1885 --check`: reproduces with 0 silent differences.
- `docs/_validate.py bonn1885` (model `de-modern`, 167 cipher letters): see `profile.json` `outcome.validation` (verdict `pass`).
- `docs/_check_reading.py bonn1885`: checked locally.

## Transcription doubts

- `Ofggvi` (line 1) - read: `Ofggvi`; checked: image (5x-6x zoom), decode, transcription (blind copies); compared directly with capital `O` in `(Ozon)` and capital `D` in `Der` on the same *Bonner Zeitung* scan, char 1 is Fraktur capital `O` (oval bow without the protruding lower foot of `D`) and char 2 shows the worn right crossbar of `f`, giving `Mutter`.
- `yirvu` (line 3) - read: `yirvu`; checked: image (5x zoom), decode, transcription (blind copies); char 3 `r` is lightly inked (faintly struck vertical stem with faint top-right shoulder, no dot, no lower-left tail); `r` is the image-alone call, confirmed by key (`brief`).
- `hxſivryvn.` (line 3) - read: `hxſivryvn.`; checked: image (5x zoom), decode, transcription (blind copies); char 7 sits at x-height with no ascender and the leftward descender tail of Fraktur `y` (matching `yirvu` beside it), giving `schreiben.`.
- `ſvioznn.` (line 7) - read: `ſvioznn.`; checked: image, decode; the first version of this folder read char 6 as `u` (a turned sort). The project review of 29 December 2026 (AI, PR #4984) looked at the pixels of the same scan crop: the two stems of char 6 are joined at the top and open at the foot, as in the `n` beside it and in `wvrn`, while the `u` of `bmumig` is open at the top and joined at the foot. It is `n`, and the word is `hermann` as the key gives it.

## Remaining gaps

- `bmumig` (`[s]ofort`), `lmbgpztvinw` (`po[s]tlagernd`), `avrgviv` (`[w]eitere`): 3 words, blocker: needs-physical-access. All three are clear single-letter hot-metal typesetting slips on the printed newspaper page; only the original advertisement slip submitted to the *Bonner Zeitung* office (not known to survive) could confirm the author's handwritten letters.

## Escalation

- [x] siblings: scanned 250 advertisement pages (pp. 3-4) of *Bonner Zeitung* (June-November 1885) plus 1883-1888 full-paper and 1884-1886 multi-paper Atbash queries; no sibling notice found.
- [x] clear-pages: checked surrounding issues for a clear reply mentioning `Z. A.` or `Hermann`; none found.
- [x] known-keys: no prior key needed; recovered from ciphertext alone.
- [x] print: web searches and repository checks found no prior mention or reading of this notice.
- [x] key-rebuild: complete (`derive_key.py`).
- [x] retry: verified by two transcriptions (the second blind) and 3x crop inspection of every Fraktur glyph.

## Prior art

Searches of 29 December 2026 across this repository's targets, open and closed issues, and pull requests, and web searches for *Bonner Zeitung*, `Ofggvi`, `lmbgpztvinw`, `yvavrxsnfnt`, and the decoded opening words returned no prior mention or reading.

## Sources and licence

`sources.tsv` lists the Deutsches Zeitungsportal item link, the `zeitpunkt.nrw` IIIF native crop URL (Universitäts- und Landesbibliothek Bonn), and the SHA-256 hashes of the raw scan crop and ALTO XML. The newspaper issue is from August 1885 (out of copyright; provided openly without an account through Deutsches Zeitungsportal and zeit.punkt NRW under Public Domain Mark 1.0). No image is committed to this folder.

## Files

`transcription_1885-08-17.txt`, `decryption_1885-08-17.txt`, `reading_1885-08-17.md`, `translation_1885-08-17.md`, `key.tsv`, `slips.tsv`, `sources.tsv`, `derive_key.py`, `decode.py`, `replay.py`, `replay.tsv`, `replay.json`, `validation.tsv`, `NOTES.md`, `profile.json`, `SHA256SUMS.txt`.

## Credit

Andrew Beling, with AI agents, 29 December 2026: discovery, native-scan transcription, blind second transcription, ciphertext-only key recovery, reading, translation and verification. No person has compared the letters with the scan yet.
