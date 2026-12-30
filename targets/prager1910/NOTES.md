# Anna and Agnes: nine enciphered personal notices in Prager Tagblatt, March to July 1910

Status: read (29 Dec 2026): all nine notices are read. Eight have zero holes (`100.0%` exact from the scan alone); the ninth (21 May, 5 of 7 exact) has 2 single-token slips and is read by the short-text floor (README Conventions: under 40 cipher words, at most 2 holes). Together: 21 cipher words (111 cipher number tokens, including 6 null tokens `< 6` in May) in one key, of which 19 of 21 words (`90.5%`, short-text floor) and 109 of 111 tokens (`98.2%`) match the key straight from the native scans with no emendation. Key state: recovered from the ciphertext alone. No earlier reading found.

## The notices

All nine appear in the classified personal-advertisement section (*Kleiner Anzeiger* / *Correspondenz*) of *Prager Tagblatt* (Prague), printed in Fraktur clear text with sensitive words enciphered as dot-separated Arabic numerals (`6` to `31`, plus null digits `1` to `4` below `a = 6` in the three May notices). Clear text inside `{ }` is left uncounted.

| Issue | Page | Ad no. | Signed / addressed | Cipher words | Exact from scan alone | Slips | Floor used | Read before us |
|---|---|---|---|---|---|---|---|---|
| 15 March 1910 | 24 | 6591 | Anna. | 2 | 2 (100.0%) | 0 | no | no |
| 20 March 1910 | 63 (ANNO scan p. 59) | 7202 | Anna. | 2 | 2 (100.0%) | 0 | no | no |
| 27 March 1910 | 150 | 8145 | Anna. | 3 | 3 (100.0%) | 0 | no | no |
| 6 May 1910 | 18 | 8824 | Anna. | 1 | 1 (100.0%) | 0 | no | no |
| 19 May 1910 | 24 | 654 | Deine, nur D. Agnes. | 1 | 1 (100.0%) | 0 | no | no |
| 21 May 1910 | 21 | 866 | Küsse Anna. | 7 | 5 (71.4%) | 2 (`[w]art`, `h[o]tel`) | yes | no |
| 19 June 1910 | 54 | 4760 | Anna. | 3 | 3 (100.0%) | 0 | no | no |
| 6 July 1910 | 17 | 6672 | Anna. | 1 | 1 (100.0%) | 0 | no | no |
| 25 July 1910 | 8 | 2170 | Deine Anna. | 1 | 1 (100.0%) | 0 | no | no |
| All nine | | | | 21 | 19 (90.5%) | 2 | yes | |

## How the cipher works

Each letter of the standard 26-letter alphabet (`a` to `z`) is replaced by its 1-based alphabetical position plus five: `a = 6, b = 7, c = 8, ..., z = 31` (`key.tsv`). Numbers below `a = 6` (`1` to `5`, of which `1`, `2`, `3`, and `4` appear in May 1910) act as nulls (`""` in `key.tsv`): `1.` before `samst.` (19 May), `3` after `samst.` (6 May), and `2, 2, 3, 4` inside `kus`, `zeichen`, `[w]art`, and `drei` (21 May). Letters within a word are separated by periods, and adjacent enciphered words are separated by an em-dash `—` or space.

A worked line (19 June 1910, token by token):

    10  14  19  —  10  19   9  10  ...  23  14   8  13  25  10  23
     e   i   n  —   e   n   d   e  ...   r   i   c   h   t   e   r

"Willst Du nicht selbst ein — Ende machen, daß wir selbst uns. Richter sind?": "Do you not want to make an end of it yourself, so that we are our own judges?"

## What was happening

- **The paper.** *Prager Tagblatt* (1876–1939), Prague's leading German-language daily, carried private personal ads in its *Kleiner Anzeiger* / *Correspondenz* pages (20 Heller per line for the correspondence rubric in May 1910, visible in the header on 6 May).
- **The correspondence** (German: `reading_<date>.md`; English: `translation_<date>.md`), spanning four months from March to July 1910, signed `Anna.` (eight notices) and `Agnes.` (19 May), addressing `Emilie` / `Emilia` and an unnamed partner:
  - *15 March* (`Anna.`): asks gently whether he will give her Tuesday and Saturday morning (*samstag — vorm.*).
  - *20 March* (`Anna.` to `Emilie`): notifies Emilie of a letter waiting in *Weinb[erge]* (Vinohrady) and tells her not to write (*schreib*) yet about her latest travel proposal (*reise*).
  - *27 March* (`Anna.`): asked in vain for a letter, tells Emilia Tuesday's letter is in the usual place, and scolds them: "Why are you (*seid ihr*) all such misers (*geizkragen*)?"
  - *6–19 May* (`Anna.`, `Agnes.`): arranges Saturday (*samst.*) meetings after lamenting two lonely days and an urgent departure.
  - *21 May* (`Anna.`): saddened, asks for a kiss (*kus*) in *Nusle* (a Prague district) if he has afternoon time, asks him to write or give a sign (*zeichen*), and promises to wait (*[w]art*) from 2:30 (*halb drei*) next to *Hotel Stern* (*h[o]tel stern*).
  - *19 June* (`Anna.`): asks whether he does not want to make an end (*ein ende*) himself so they are their own judges (*richter*).
  - *6–25 July* (`Anna.`): prepares a long letter for Saturday (*sam.*), then pleads on 25 July for him not to be angry and to come soon because she is very ill (*krank*).
- **Who.** None of the real individuals is identified. The names `Anna`, `Agnes`, and `Emilie` / `Emilia` plus Prague addresses (`Weinb.`, `Nusle`, `Hotel Stern`) point to the same Prague circle using a shifted dot-numeric key.

## The key

One fixed arithmetic rule (`plain_index + 6`, standard 26-letter alphabet `a = 6` to `z = 31`, with unused numbers `1` to `5` below `a = 6` serving as nulls) with no free choices (`derive_key.py` recovers it uniquely from the ciphertext alone, scoring `-2.4108` vs runner-up `-8.2668` on the `de-modern` order-4 character LM). Nineteen of the 26 letters occur in the corpus (`b, f, j, p, q, x, y` do not occur).

## Slips of the print

Every departure from `key.tsv` is listed in `slips.tsv` and marked `[ ]` in the readings; both count as holes in `read_share` and `fraction_read`.

| Notice | Printed | Key gives | Reading | Kind | Detail |
|---|---|---|---|---|---|
| 21 May 1910 | `26.3.6.23.25` | `uart` | `[w]art` | print/writer slip | cipher `26` (`u`) set for `28` (`w`); null `3` omitted by `key.tsv` |
| 21 May 1910 | `13. 10.25.10.17.` | `hetel` | `h[o]tel` | print/writer slip | cipher `10` (`e`) set for `20` (`o`) |

## How it was found

1. Full-text searches of Austrian Newspapers Online (ANNO, Österreichische Nationalbibliothek) across *Prager Tagblatt* (1909–1911) for shifted numeric German words and 3–4-letter morphemes in `A=6..Z=31` located all nine notices from 15 March to 25 July 1910.
2. Full-resolution native ÖNB page scans (`~2583 x 3840` px) were downloaded for all nine issues and transcribed twice by AI agents, the second completely blind (given only the 9 image crops, with no key, plaintext, or first copy). Every digit agreed across both transcriptions.

## Checks

- `derive_key.py --check`: recovers `A=6..Z=31` (with `1..5` null) uniquely from the ciphertext alone (`-2.4108` vs runner-up `-8.2668`) and reproduces `key.tsv`.
- `decode.py --check`: reproduces all nine `decryption_<date>.txt` files and `validation.tsv`, and confirms 19 of 21 cipher words (`90.5%`, short-text floor) and 109 of 111 cipher tokens (`98.2%`) exact from the native scans alone, with 2 slips.
- `docs/_replay.py prager1910 --check`: reproduces with 0 silent differences (`19/21` words `90.5%`, `109/111` keyed units `98.2%`, `0` polyphony).
- `docs/_validate.py prager1910` (model `de-modern`): verdict `pass` (105 letter tokens, 19 types, score `-2.411`, random keys `z = 6.8`, shuffled refit `z = 4.9`; see `profile.json` `outcome.validation`).
- `docs/_check_reading.py prager1910`, `docs/_check_profile.py prager1910`, `docs/_check_terms.py prager1910`, `docs/_check_writeup.py --gate`: checked locally.

## Transcription doubts

- `31.` in `12. 10. 14. 31. 16. 23. 6. 12. 10. 19.` (27 March, L6) - read: `31.` (`z` in `geizkragen`; first digit faded on left middle, retaining rounded lower loop that rules out `2`); checked: image, decode, two transcriptions (second blind).
- `1`, `2`, `3`, `4` in the May notices (6 May `3`, 19 May `1.`, 21 May `2, 2, 3, 4`) - read: null digits below `a = 6` (`""` in `key.tsv`; on 6 May `3 gegen Abend?` could alternatively be clear-text "3 [o'clock] toward evening"); checked: image, decode, two transcriptions (second blind).

## Remaining gaps

- `[w]art` and `h[o]tel` (21 May): 2 words - blocker: needs-physical-access; clear single-token slips (`26` for `28`, `10` for `20`) on the native ÖNB scan. Only the original handwritten advertisement slip submitted to the *Prager Tagblatt* office (not known to survive) could distinguish writer from compositor error.

## Escalation

- [x] siblings: searched *Prager Tagblatt* across 1909–1911 using 60+ encoded words and common German 3–4-letter morphemes in `A=6..Z=31`; found these nine notices and nothing further in this key.
- [x] clear-pages: no printed solution or editorial explanation found.
- [x] known-keys: no prior key needed; recovered from ciphertext alone.
- [x] print: web searches and repository checks on 29 December 2026 found no earlier reading or mention of this series.
- [x] key-rebuild: complete (`derive_key.py`).
- [x] retry: every digit verified on native `~2583 x 3840` px ÖNB scans by two AI transcriptions, the second completely blind.

## Prior art

No earlier reading found in this repository (targets, issues, pull requests) or web searches on 29 December 2026.

## Provenance and licence

Scans: Österreichische Nationalbibliothek, ANNO (`anno.onb.ac.at`, public domain 1910 newspaper issues; exact page URLs and SHA-256 hashes in `sources.tsv`; no scan images committed). Transcriptions, key, scripts, readings, notes and translations by Andrew Beling (ajbeling), with AI agents, CC BY 4.0. No person has compared the transcriptions with the scans yet.
