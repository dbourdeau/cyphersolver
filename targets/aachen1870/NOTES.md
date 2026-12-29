# Parcel from Billerbeck: enciphered personal notice in Echo der Gegenwart, Aachen, 21 October 1870

Status: read (29 Dec 2026). One notice, 27 cipher words, 136 cipher letters. From the scan alone, all 27 of 27 words (100.0%) are exactly what the key gives, with zero print slips and zero doubtful signs. Key state: recovered from the ciphertext alone. No earlier reading was found.

## The notice

| Issue | Place | Type | Words | Exact from the scan alone | Holes | Read before us |
|---|---|---|---|---|---|---|
| Friday 21 October 1870 | p. 6, right column (above *Stadt-Theater zu Aachen*) | Antiqua (roman), 6 lines | 27 | 27 (100.0%) | 0 | no |

## How the cipher works

Each letter is shifted four places backward in the 25-letter German alphabet without `j` (`a b c d e f g h i k l m n o p q r s t u v w x y z`; plain `a` becomes `w`, `b` becomes `x`, `c` becomes `y`, `d` becomes `z`). To decipher, shift every letter four places forward in the same 25-letter sequence (`key.tsv`). Word division, capitals, punctuation and line-end hyphens are kept. Umlauts are spelled out (`naechster`, `gehoerig`).

A worked line (opening four words, sign by sign):

    L w m q a p    w q o    X e g g a n x a y f    w i c a f k h h a i
    P a q u e t    a u s    B i l l e r b e c k    a n g e k o m m e n

"Paquet aus Billerbeck angekommen": "Parcel from Billerbeck arrived."

## What was happening

- **The paper.** *Echo der Gegenwart* (1848-1935) was a Catholic daily published in Aachen, in the Prussian Rhine Province. The notice stands at the end of the classified advertisements on page 6 of Friday 21 October 1870, immediately above the theatre programme (*Stadt-Theater zu Aachen*).
- **The notice** (German: `reading_1870-10-21.md`; English: `translation_1870-10-21.md`). The writer confirms that a parcel from Billerbeck (a town in Westphalia, about 150 km northeast of Aachen) has arrived, complains that "they would not let me in to see you, because the Father (*der Pater*) has forbidden speaking with me", and promises to "take him properly to task in the next few days" (*Ich fasse ihn daher naechster Tage gehoerig*). The date falls during the Franco-Prussian War (October 1870), when Aachen lay close to the Belgian border and hosted military hospitals and religious houses, though the notice itself gives no clue as to whether the "Pater" was a confessor, convent superior, hospital chaplain or school director.
- **Who.** Neither sender nor recipient is named.

## The key

One uniform shift (+4 to decode) across the 25-letter alphabet omitting `j`, with no free choices (`derive_key.py` recovers it uniquely from the ciphertext alone). In the 27 words read, 23 of the 25 cipher letters appear; only t, u (plain x, y) do not occur in this short German text. Their values follow directly from the cyclic rule. The same 25-letter Caesar -4 rule was later used independently in a 1887 correspondence in *Kölnische Zeitung* (`targets/koelnische1887`).

## Slips of the print

None. Every word decodes cleanly as printed (`slips.tsv` is empty).

## How it was found

1. An automated search of the Deutsches Zeitungsportal full-text index (Deutsche Digitale Bibliothek public Solr API) for pairs of common German words shifted across 1840-1918 newspapers flagged this notice on 29 December 2026 via Caesar -4 tokens (DDB ALTO OCR strings `eyd` and `jeydp` for printed `eyd` and `ieydp`).
2. A full-text scan of *Echo der Gegenwart* advertisement pages (pages 4-6) from September through December 1870 found no other notice in this cipher.
3. The native-resolution scan crop (from a 4252 x 6213 px ULB Bonn scan via `zeitpunkt.nrw`) was transcribed independently by two AI agents, the second working completely blind (no key, no plaintext, no first copy). Both copies agreed on every letter of all 27 words.

## Checks

- `derive_key.py --check`: recovers the 25-letter shift +4 uniquely from the ciphertext alone and reproduces `key.tsv`.
- `decode.py --check`: reproduces `decryption_1870-10-21.txt` and `validation.tsv` and confirms 27 of 27 words (100.0%) exact.
- `docs/_replay.py aachen1870 --check`: reproduces, 27 of 27 words exact, 0 silent differences.
- `docs/_validate.py aachen1870` (model `de-modern`, 136 cipher letters): see `profile.json` `outcome.validation` (verdict `pass`).
- `docs/_check_reading.py aachen1870`: checked locally (1870 spellings `Paquet`, `naechster`, `gehoerig` explain any modern-lexicon misses).

## Transcription doubts

- `hep` (line 4) - read: `hep`; checked: image, decode, transcription (two copies); the blind copy noted a narrow `e` whose crossbar is visible and lower-right curve nearly closed (`e` or `o`); the crossbar settles it as `e`, giving `mit`.

## Remaining gaps

None. All 27 of 27 cipher words are read directly from the scan without emendation.

## Escalation

- [x] siblings: full-text trigram-difference scan of *Echo der Gegenwart* pages 4-6 for September-December 1870 (200 pages scanned) plus 1870-1871 keyword queries found no other notice in this cipher.
- [x] clear-pages: no clear reply or printed solution was found in surrounding issues.
- [x] known-keys: no prior key needed; recovered from ciphertext alone.
- [x] print: web searches and repository checks found no prior publication or reading of this notice.
- [x] key-rebuild: complete (`derive_key.py`).
- [x] retry: every letter verified by two copies (the second blind) on the native 4252 x 6213 px scan crop.

## Prior art

Searches of 29 December 2026 across this repository's targets, open and closed issues, and pull requests, and web searches for *Echo der Gegenwart*, printed `Lwmqap` (and DDB ALTO OCR `Lwmgap`), `olnaydai` and the decoded opening words returned no prior mention or reading.

## Sources and licence

`sources.tsv` lists the Deutsches Zeitungsportal item link, the `zeitpunkt.nrw` IIIF native crop URL (Universitäts- und Landesbibliothek Bonn), and the SHA-256 hashes of the raw scan crop and ALTO XML. The newspaper issue is from October 1870 (out of copyright; provided openly without an account through Deutsches Zeitungsportal and zeit.punkt NRW under Public Domain Mark 1.0 / German public-domain digitization rules). No image is committed to this folder.

## Files

`transcription_1870-10-21.txt`, `decryption_1870-10-21.txt`, `reading_1870-10-21.md`, `translation_1870-10-21.md`, `key.tsv`, `slips.tsv`, `sources.tsv`, `derive_key.py`, `decode.py`, `replay.py`, `replay.tsv`, `replay.json`, `validation.tsv`, `NOTES.md`, `profile.json`, `SHA256SUMS.txt`.

## Credit

Andrew Beling, with AI agents, 29 December 2026: discovery, native-scan transcription, blind second transcription, ciphertext-only key recovery, reading, translation and verification. No person has compared the letters with the scan yet.
