# lechfeld1904: cipher postcard from Munich to Lager Lechfeld, 12 July 1904 (HCP 898, catalogue 5307)

Status: in progress (maintainer review of issue #1747, 10 Dec 2026). The reading is Youngwoo Yoon's (with OpenAI
ChatGPT), filed here from the issue. It is complete in sense and reaches the read bar by the strict count (98 of 103
cipher words, 95.1%), but the transcription has not yet been checked against the scan by the maintainers: the
HCPortal image host was refused by this review session's network, which is not an outside blocker. The write-up
waits for that check and a cipher crop for the page (Remaining gaps).

Catalogue 5307 (claimed for Youngwoo Yoon, issue #1747). Tobias Schrödel's historical cryptographic postcard
collection, HCPortal cryptogram 898 (`cpc_1904-07-12_DE_Munchen_DE_Augsburg_`), DECODE record 3110 (not opened here).
Picture side: https://api.hcportal.eu/media/2754/cpc_1904-07-12_DE_Munchen_DE_Augsburg__pic.jpg; reverse:
https://api.hcportal.eu/media/2755/cpc_1904-07-12_DE_Munchen_DE_Augsburg__adr.jpg. A second reproduction is in
T. Schrödel, "Cryptographic postcards", HistoCrypt 2021 (https://doi.org/10.3384/ecp183166), section 6, last page,
lower right (caption "July 1907"; the heading, the arrival stamp "04" and the catalogue give 1904, per the contributor).

## The card (from the contributor's description and the independent notes of JOPPA5/hcsolve, not seen here)

- Picture side: a clear heading in German Kurrent, *München, 12. Juli 1904. Mein lieber Gustel! Herzlichen Dank für
  deine lb. Karte!* (hcsolve independently read "für deine lb. Karte!"), then a right column of 16 cipher lines over
  the picture, a left column of 16 lines over the dark photo area, one line along the left edge (card turned 90°
  anticlockwise) and the signature repeated along the bottom edge. An upside-down clear note along the top reads, per
  the contributor, *[?name] läßt dich herzlichst grüßen*.
- Reverse: the postal address to Lager Lechfeld (the training ground near Augsburg) and a first name, Hans, per the
  contributor.

## System and key

A monoalphabetic substitution of German in 25 invented signs (`key.tsv`), with word divisions marked by a separate
cross; the same sign, curled, is the letter c inside a word (always in ch). ä, ö and ü are marked forms of the signs
for a, o and u. One sign, the tall 6-like ending of the signature (`?`), has no value. Figures (½) and abbreviation
points pass through.

`transcription.txt` (sign classes per line), `key.tsv`, `decode.py` (writes `decryption.txt`; the output is identical,
line for line, to the decipherment in the issue, rerun 10 Dec 2026), `reading_de.md`, `translation_en.md`.

## How the key was obtained (contributor's account, issue #1747)

A rough transcription of the right column alone, merging some slants and ladders, was attacked by simulated annealing
(C++, letter swaps, German character n-grams from wordfreq 3.1.1). It gave fragments: "du dist erst um", "eine nase
gekomen wir sind", "oder donerstao wieder". Enlarged scans and the HistoCrypt reproduction then split the ladders
(G/H), loops (8/B) and slants (i/!/I/T); the pattern word GTqH3T2 gives *gekomen* twice and PTqH3T2 *bekomen*. The
clear text of the card was used during review to check the place in R03 (Lager Lechfeld, from the address) and the
name in R13 (Gustel, from the salutation). OpenAI ChatGPT (GPT-6) assisted with research, visual transcription, code
and the reading.

**Outcome method: key recovered based on adjacent plaintext**, the contributor's own category. The key was found by
annealing on the cipher alone, which would be ciphertext-only, but two words were checked against the clear address
and salutation on the same card while the sign classes were being settled, and the contributor classes it by that
use. We keep the more conservative class.

## Review, 10 Dec 2026 (Claude for the maintainers)

- Mechanical: `decode.py` applies `key.tsv` to `transcription.txt` and reproduces the issue's decryption at every line
  (34 lines, 0 differences).
- Independent transcription: JOPPA5/hcsolve's notes of 3 Nov 2026 (Claude Opus 5.5; commit 48e850e, read 10 Dec 2026)
  give a provisional transcription of the first eight lines of the right column, made without a key. They agree group
  for group with Youngwoo Yoon's lines R01-R08. The differences are sign classes hcsolve merged and the contributor
  split (hcsolve H for both ladders G/H, i for both dotted slants i/!, 88 for B, L for P in R01, T and i in R03), and
  hcsolve took the cross as a separator only, where in 26x! (nach) and 26x!-type groups it is the letter c. Under the
  contributor's key, hcsolve's R04 `HTphiH3T2 x S6/ x 886k x i6` gives oekomen das vvar ia (gekomen das war ia with
  G and B split), its R06 `Sw x TI2T x 26/i x PTphiH3T2` du etne nasi bekomen (du eine nase bekomen). No sign-by-sign figure is computed, since hcsolve's sign names are not
  the same inventory.
- Sense: the 103 cipher words build continuous, idiomatic German with the writer's habit of single consonants for
  doubles (gekomen, mitwoch, könen), and three places on the card agree with its clear text without being forced
  (Lager Lechfeld = the address, Gustel = the salutation, Hans = the name on the reverse). For a 25-sign
  monoalphabetic substitution a text of this length that reads throughout leaves no room for a different key.
- Not done here: the scan. api.hcportal.eu was refused by this session's network proxy (10 Dec 2026), so no sign was
  checked on the image by the maintainers, and the page's cipher crop could not be cut.
- Contamination: the card is listed "Not solved" on HCPortal (per the contributor, 10 Dec 2026). JOPPA5/hcsolve's notes
  (3 Nov 2026) give a sign inventory and a provisional transcription but no key or reading; the contributor consulted
  them. No earlier reading was found in the AI register of HCPortal (contributor) or in this repository (the
  sweep of 8 Dec 2026 that made the lead found none).

## Count (strict, cipher words only)

103 cipher words in `reading_de.md` (über alles counted as two words, erwarte as one; ½ not counted; the clear
heading, salutation, top note and address not counted). Holes: *[?denekeler]* (R11, the key gives the letters but no
word; *auf den Keller gehen* would leave an extra e), *schau[e]n* and *wi[e]* (L01-L02, two strokes without the cap of
T read as e), and *Hans[?]* twice (L16 and M02, the unvalued ending sign). **98 of 103 read, 95.1%.** Herr Zeiler (R08)
and Lidi (L01) are counted as read: the key gives the letters; who they are is not known.

## Transcription doubts

All doubts are the contributor's, checked on the scan by the contributor and against the decode here; none was checked
on the image by the maintainers (host refused by this session's network).
- angular sign (R03, also in *auf*) - read: ^ = f; checked: decode, transcription (hcsolve reads R03 otherwise: LTTk iiLS); fits lechfeld and auf; extra stroke near ch in R03 not resolved
- marked ladder (R02) - read: O = ö in zwölf; checked: decode; a parallel marked ladder in L11 (können)
- small mark over the alpha (R05) - read: A = ä in spät; checked: decode
- dash cluster (R02, R05, R08, R14, R16) - read: - = z; checked: decode, transcription (hcsolve: "---" / "-.-" in the same places); gives zwölf, zu, Zeiler, jetzt, zur
- first loop of R11 group 3 - read: S = d (dan), not B; checked: decode; closer to d of dan than b of aber, per the contributor
- R13 blot over recht - read: k T x ! I; checked: decode; the cap over the second sign survives, per the contributor
- L01-L02 two strokes without caps - read: I (t) in schautn, wit; checked: decode; with caps (T = e) schauen, wie; kept as holes
- L05-L06 ich er / warte - read: erwarte split across the line; checked: decode
- M01 first sign of küse and several dots - read: q = k; checked: decode; less distinct on the scan, per the contributor
- signature ending (L16, M02) - read: unvalued (?); checked: decode; Hans agrees with the name on the reverse; a diminutive (Hansl) is possible

## Remaining gaps

- Transcription not checked on the scan by the maintainers, and no cipher crop for the page - blocker: workable; api.hcportal.eu was refused by this review session's network on 10 Dec 2026 (not an outside blocker); a session that can reach the HCPortal images checks the ten doubts above and cuts the crop
- R11 *denekeler* - blocker: workable; the letters are given; a place or venue in or near Munich (auf den Keller?) not identified
- L01-L02 *schautn wit* (schauen wie) - blocker: workable; whether the caps are on the card is an image question
- Signature ending, twice (L16, M02) - blocker: workable; one sign with no value, an image question (flourish or l)

## Escalation

- [n/a] siblings: a single postcard; the other Schrödel cards are by other writers
- [x] clear-pages: the clear heading, salutation and address are on the card and agree with R03, R13 and the signature
- [n/a] known-keys: an ad hoc sign alphabet; no key of this writer is known
- [x] print: Schrödel, HistoCrypt 2021, section 6 (the card is reproduced, no reading); HCPortal and its AI register (not solved); JOPPA5/hcsolve notes (no key)
- [x] key-rebuild: the full alphabet is recovered except the signature ending
- [ ] retry: the four open words on the scan, once it can be opened
