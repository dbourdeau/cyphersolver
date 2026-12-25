# zaluski1734: a margin line from besieged Gdansk (BN Warsaw, Rps III.3234/2, f. 138)

**Status: no write-up. Already deciphered in print.** Four words, 36 letters, read with the rule the writer states in the same letter. The letter, the rule, the cipher line and its decipherment are printed in *Korespondencja Józefa Andrzeja Załuskiego 1724-1736* (Źródła do dziejów nauki i techniki, 1967), no. 249. The line was decoded here before the edition was found, and the result is the same. What this folder adds is a transcription from the image.

## The document
Biblioteka Narodowa, Warsaw, Rps III.3234/2 (correspondence of J. A. Zaluski, 1734, vol. 2), f. 138-139; Polona digitisation, scans 284-287 counted from 0. A letter in Polish headed "Mon tres ... Frere", dated "w Gdansku 1734 9 Juny" (f. 139r), addressed on the outer leaf to the Crown Referendary Zaluski in Rome. A pencil note on f. 138 names the writer as Marcin Zaluski; the signature on f. 139r is partly cancelled. The body, in clear, reports on the siege.

## The rule, as written at the head of the letter
> Jezeli cierpliwosc będzie toby cyfry mogły / bydz miasto a pisac b miasto b pisac a, miasto / c pisac d miasto d pisac c y tak daley a co / słowo to pisac † zeby wkupie były wszytkie słowa / a przecię kazdego była dystynkcya.

"If there is patience, ciphers could be like this: instead of a write b, instead of b write a, instead of c write d, instead of d write c, and so on; and at each word write †, so that all words run together and yet each is set apart." Two copies by separate agents agree (the second saw only a crop of this paragraph).

Only a-b and c-d are given. The alphabet is fixed by the line itself: in `qsyzkbdknmnl` y and z are exchanged, which gives the 24 letters without j and v: ab cd ef gh ik lm no pq rs tu wx yz. g-h, t-u and w-x do not occur.

## The line
Written sideways in the left margin of f. 138r.

    cipher   rdkribl † rfscfdyokf † qsyzkbdknmnl † imbokbl
    decoded  sciskam † serdecznie † przyiaciolom † klaniam

Modern spelling: "ściskam serdecznie, przyjaciołom kłaniam": "I embrace you warmly; my respects to the friends."

## Checks
- Signs: second copy by a separate agent from crops of the margin, without key, reading or language: the same 36 letters (`blind_copy.txt`); it wrote the word signs as "t". Its one real doubt, the o of the last word (or looped d, or b), does not change the word: only o gives a Polish word.
- Control (`PREREG.md`, `control.py`, output `control.out`): written after the reading was known, so not blind and not a held-out test. The letter's key gives 1 of 4 words present in `targets/forbes1760/audit_lexicon_pl1760.txt` (serdecznie); 5000 random reciprocal pairings give none. The three other forms are not in that list. `control_folded.py`, added after that result, folds diacritics and j/i: same figures. The evidence for the reading is the writer's own rule and the four Polish words, not this control.
- No plaintext of the line on f. 138-139 (scans 284-287 looked at; 283 is an earlier letter in Italian signed Martino Zaluski).
- The crossed-out lines on f. 139r are cancellations, not examined further.

## Searches (24 December 2026)
targets/, catalogue.json, research/ at 295b73cc; 48 open pull requests; issues; DECODE public search (no record for Zaluski); two web searches; Cryptiana index page. Printed editions of the Zaluski correspondence were not consulted by the contributor.

The review of pull request #3536 found the edition the same day, in Google Books extracts ([volume](https://books.google.com/books?id=UjvRAAAAMAAJ)). It gives the line as `rdkribltrfscfdyokftqsyzkbdknmnltimbokbl`, with the word sign written t, and the words *ściskam serdecznie, przyjaciołom kłaniam*. It dates the letter 4 June 1734; this folder reads 9 June. The page itself was not seen, and the date is not settled.

## Images and access
Polona (National Library of Poland), public pages, fetched on 24 December 2026 by a declared program (`private-research-fetch/1.0`), one stream, 10 seconds between requests; no robots rule found and no term against automated reading in the rules read the same day. Images are kept privately; none is in this folder.

## Lead for later
On scan 215 of the same volume A. S. Zaluski advises writing secrets in cipher, with the key held by the ambassador (reported by the screening pass, not re-read here).
