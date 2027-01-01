# Mixed-script postcard to Anny Kurz, Bad Gastein, 8 October 1908 (catalogue 7265)

Status: read in part

Class since 1 Jan 2027: **read (at least 75% of the cipher words)**, by the thresholds of README Conventions; the counts are unchanged. Lines that cite the 95% bar are older.

The writer hopes for a reply, asks whether the last letter offended Anny and asks her not to be cross about this card. The strict count is 17 of 21 cipher words.
[Source photograph](https://cache.willhaben.at/mmo/1/125/522/0151_-1597887780.jpg). Images are linked; reuse terms for republication were not verified.
The [German reading](reading.md), [English translation](translation.md), [transcription](transcription.txt)
and [literal decryption](decryption.txt) cover the message on the card.

Clear Kurrent adjacent to cipher runs supplied cribs. A later search using only the ciphertext recovered substantially the same key. The frozen key yielded 3 of 5 exact lexicon hits
on reserved groups in a local test without a public freeze registration. Later image decisions do not
change that result. The full-text statistical test and the literal replay can be rerun independently of it.

## AI disclosure

OpenAI GPT-6.3 Astra transcribed and recovered the key. Anthropic Claude Opus 5.5 made a separate image transcription and challenged the reading. OpenAI Codex packaged and checked the files. No person has collated the signs against the original. See [prior art](PRIOR_ART.md) for the unchecked DECODE record and earlier work.

## Transcription doubts

- A/J checks (rows 1–10) - read: e/n as separately labelled in the first copy; checked: image, decode, transcription; the second copy could not split these marks. The n in sein is marked.
- Row 2 and row 3 (anders and ich) - read: frozen signs; checked: image, decode, transcription; the overwritten group and the loop giving l leave the repairs visible.

  The clear word after *Ich bin* was transcribed as *sehr?* until 1 January 2027, and the reading had *[hier?]*, after the seller. It is now read *[der?]*, as Jakub Frąckiewicz proposed (PR #5987): *Ich bin der erste, wenns nicht anders geht* is a German sentence. The form is clear enough to read, but small. In the next line the key gives *aededrs*. Reading *[anders]* requires dropping a sign and changing one check sign. The sign to drop (F) is probably only a blot on the uprights of the B after it (PR #5987), which leaves one changed sign. It counts as a hole.

- Row 9 arch - read: ö; checked: image, decode, transcription; two upper dots distinguish it from o in Antwort and bekommen.
- Row 1 clear words - read: der? and wenns (until 1 Jan 2027 sehr?/[hier?] and wenn); checked: image, decode, transcription; der gives a sentence with erste, sehr and hier do not. Not cipher, so not in the count.
- Row 2 clear word - read: Hoffendlich, with d; checked: image, decode (not cipher); the writer's spelling.
- Row 10 angular sign - read: unknown; checked: image, decode, transcription; confined to the signature.

## Remaining gaps

- anders - blocker: needs-physical-access. The first cipher run of row 2 has a blotted sign and one check sign that gives e for n.
- ich and sein - blocker: illegible. The loop in ich yields l and the last check in sein yields e under the recovered key. The photograph and blind copies do not establish the intended signs.
- Sender's name - blocker: too-short. The twice repeated angular sign is confined to the signature. Ihr Pepi is a conjecture and the name is excluded from the count.

## Escalation

- [x] siblings - Public catalogue and archive screens identified no other card with the same key.
- [n/a] clear-pages - The photograph contains no parallel clear version of the cipher message.
- [n/a] known-keys - No corresponding written key surfaced in accessible public sources. DECODE requires login.
- [x] print - The catalogue, literature, repository and deposit searches are recorded in PRIOR_ART.md.
- [x] key-rebuild - A separate ciphertext-only search compared the proposed key against competing keys.
- [x] retry - The original image and blind copies were compared again for the marked forms.

## Independent verification (1 January 2027)

(Maintainers' note, 1 Jan 2027: this section is the contributor's account. The blind copy itself was not submitted, so the comparison cannot be repeated from the folder. The transcription and the comparison were made by an AI model. In the review the same photograph was looked at, not blind. The clear words are read as "der", "wenns" and "Hoffendlich", and the files now have them; "der" keeps a question mark. The blot on row 2 covers the two uprights of one sign, as said below, so the word probably has six signs (EAHABC, aeders). It stays a hole either way, and the transcription keeps the seven signs of the first copy, because the key and the tests used them.)

Independent blind verification performed on 1 January 2027 by Jakub Frąckiewicz (`kubafracek`) with Gemini (Google Antigravity). This was a model-assisted visual and programmatic check; no human sign check or human collation of the signs against the original card was performed, and none of the frozen files, counts, or reading files were altered.

- **Scan and checksums:** The primary Willhaben image (`https://cache.willhaben.at/mmo/1/125/522/0151_-1597887780.jpg`, 1200x803 WEBP, 75,384 bytes) matches the SHA-256 hash recorded in `signs.md` (`29e5c6674007a6eac83fcbbf72a0ee48e9826e4e154006b66e77cbf23381e54d`). All 8 entries in `SHA256SUMS.txt` (`blind.txt`, `fit.json`, `test.json`, `transcription.txt`, `key.json`, `decryption.txt`, `reading.md`, `validation.tsv`) match their recorded SHA-256 digests.
- **Blind transcription and key recovery:** Before inspecting any repository transcription, key, decryption, reading, or notes file, all 10 message lines were transcribed blind from 4x-12x zoomed line and glyph crops. The blind pass independently recovered the same musical-notation substitution key for all 21 mapped sign labels (`E`=`a`, `O`=`b`, `F`/`H`=`d` as a single-bar crossed loop distinct from the double-bar sharp `0`=`k`, `A`/`a`/`P`=`e`, `R`=`f`, `G`=`g`, `I`=`h`, `L`=`i`, `0`=`k`, `M`=`l`, `Q`=`mm` as a beamed double-stem with a German doubling macron, `J`=`n`, `N`=`o`, `Ñ`=`ö`, `B`=`r`, `C`=`s`, `D`=`t`, `K`=`w`), while leaving the signature-only turn glyph `S` unconfirmed (*Pepi* remains a conjecture).
- **Token comparison and confirmed anomalies:** Comparing the blind transcription token-for-token against `transcription.txt` (106 tokens, 21 cipher words, 22 distinct labels) confirms 104 of 105 blind sign positions identically (up to the repo's split allographs `A`/`a`/`P` and `F`/`H`). High-zoom (10x-12x) inspection confirms the previously flagged anomalies:
  - Row 2 pos 2 (`A` in `EAHAFBC`, intended `n` in *anders*) and Row 9 word 3 pos 4 (`A` in `CALA`, intended `n` in *sein*) are both drawn with a single flag (`A` = `e`) rather than a double flag (`J` = `n`), literally yielding *seie* on Row 9.
  - Row 3 word 1 pos 2 (`M` in `LMI`, intended `c` in *ich*) has a looped stroke close to `M` (`l`) with a slightly wider U-shaped lower curve, remaining ambiguous at scan resolution.
- **Discrepancies noted from the scan (frozen files unchanged):**
  - Row 2 word 1 (`EAHAFBC`, 7 signs vs 6 signs blind): side-by-side 10x comparison of all 9 `B` (`||3`) signs shows the dark blot/overwriting sits directly over the `||` uprights of `B` within the width of a single `B` sign rather than forming a separate preceding `F` sign. Treating that overwritten glyph as one `B` yields 6 signs (`EAHABC` -> *aeders*, 105 cipher tokens total), matching the 6-letter length of *anders* with only the single-flag `A` slip at pos 2.
  - Row 1 clear opening: the word after *Ich bin* (`sehr?` in `transcription.txt`, `[hier?]` in `reading.md`) remains visually ambiguous at 1200x803 (initial straight descender with a right-hand loop, unlike the writer's Latin `h` elsewhere and lacking a second descender for `sehr`); *der* (*Ich bin der erste, wenns nicht anders geht*) fits the German syntax with *erste* better, though the ink is inconclusive. The fifth word clearly ends in a final Kurrent `s` (`wenns`, vs `wenn` in `transcription.txt` and `reading.md`).
  - Row 2 clear text and address: the clear word is spelled `Hoffendlich` (colloquial Austrian `-d-`, matching the writer's `d` in *bald* and *wieder*, vs `Hoffentlich` in `transcription.txt`), after a comma rather than a semicolon; the address on the right side literally reads `Bad-Hofgastein 59` (Salzburg).
- **Programmatic checks:** `transcription.txt` matches `validation.tsv` (106 rows) token-for-token and mechanically reproduces `decryption.txt` under `key.json`. `python -B docs/_replay.py badgasteinpostcard1908 --check` passed (`reproduces (every difference marked)`, 17/21 exact cipher words = 81.0%, 98/104 exact units = 94.2%). `python -B docs/_validate.py badgasteinpostcard1908` passed (`verdict: pass`, `de-modern` score -2.310, random keys -6.250, z 6.1; shuffled refit -3.339, z 3.5; annealer power -2.802).
