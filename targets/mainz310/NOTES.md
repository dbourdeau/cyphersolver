# A Latin prayer in a vowel-and-consonant shift, Mainz, Hs I 310, f. 1r, 16th century (contributed)

Status: read (18 of 19 words, 94.7%, short-text floor); key recovered from ciphertext-only, with a guessed text (the antiphon *Veni sancte spiritus*).

Mainz, Wissenschaftliche Stadtbibliothek, Hs I 310, f. 1r, four lines at the head of the page. Scan: Heidelberg University Library, doi 10.11588/diglit.66094, [page 0003](https://digi.ub.uni-heidelberg.de/diglit/mzstb_hs_i_310/0003), Public Domain Mark 1.0 (as the contributor reports).

Four lines of Latin on the first leaf of a theological miscellany from the Mainz Charterhouse: the Pentecost antiphon, then "Come, Lord Jesus, and grant success". The catalogue dates the lines to the 16th century. No sender or recipient.

## The key

Two cycles. Each vowel is written as the one before it in a e i o u, and each consonant as the one before it in b c d f g l m n p r s t. So a cipher vowel is read as the next vowel, a cipher consonant as the next consonant. The table is `key.tsv`. t does not occur in the cipher text. A written v is the vowel u in *vliper* and *vbbamca* and the consonant in *Vame* (twice).

## How it was found

From the letters printed in the library's catalogue (Gerhard List, *Die Handschriften der Stadtbibliothek Mainz*, vol. 3, 2006, pp. 209-214), which has them under "Geheimschrift (?)" with no reading. *as* stands where *et* would and *em* where *in* would; with those guesses lines 1 to 3 showed themselves to be the antiphon, and the rule followed. It was then applied to letters read from the scan.

## Files

`transcription.txt` (cipher text), `key.tsv`, `decryption.txt` (the output of the key, not corrected), `reading.md`, `translation.md`, `decode.py` (`--check` makes the decryption again and compares the reading with it), `validation.tsv`.

## Counts

`python decode.py --check`: 19 words, 96 letters, 1 hole. The contributor's first count was 15 of 19. Three of those four holes were settled in later looks at the scan, made with the expected text known; our own look was made with the text known too. A reader who does not accept the later looks should keep 15 of 19.

Statistical test (`docs/_validate.py`, model la-letters, 96 letters): pass. The key scores -2.290 a letter; 200 random keys average -5.473, and the best key fitted to shuffled letters reaches -2.663.

## Transcription doubts

- letter 4 of cilema (line 4) - read: e; checked: image, decode; both first readings had i (*domone*). The letter has a separate hook like the e in *em* and *efmal*; the maintainers' review of the scan agrees.
- letter 8 of npirnapupa (line 4) - read: u; checked: image, decode; both first readings had "on". The hook that marks u stands above it; the review agrees.
- p in vliper (line 3) - read: one p; checked: image, decode, transcription; the second reading had two. The catalogue has one; the review agrees.
- e in vliper (line 3) - read: e; checked: image, decode; a thick stem with a small separate head, like the e of *Vame* in line 1. A first reading without the published copy had o (issue #3510). Probable, not certain
- middle letter of aor (line 3) - read: o; checked: image, decode, transcription; it gives *eus* where the sense wants *eis*. Under an ink blot. Kept as a hole.

## Remaining gaps

- **aor, line 3** (blocker: too-short): the key gives *eus*; the sense wants *eis*. Probably a slip of the writer.

## Escalation

Not needed: read.

## Prior art

No earlier reading found: the contributor's web and repository searches, the AI Decipherment Register (HCPortal, our copy) and one web search by us. The maintainers did not open the catalogue text.

Catalogue 11865 (Mainz, Hs I 229, f. 75v) is another volume; this key was not tested on it.

## Images checked

The maintainers' AI agent compared all 19 words with the scan at Heidelberg on 23 Dec 2026. The letters agree with the transcription. No person has.

## Provenance and licence

Transcription, key, reading and translation by Jacob Houtrouw (writing as Jake Tschakka), with Claude Opus 5.5 and 5.6, CC BY 4.0, stated in issue #3430. The page was a held lead of 21 Dec 2026 in this repository (`research/hunt_2026-12-21/mss_museums/held.json`). Filed by the maintainers. The contributor's sealed plan and zip file were not opened.
