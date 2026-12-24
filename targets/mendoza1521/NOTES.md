# Francisco de Mendoza to Chièvres, Guadalajara, 12 March 1521

A letter in Spanish with one passage of 62 lines in cipher. Archivo General de Simancas, PTR,LEG,2,86,2 (PARES 12990026): cipher on views 2-4, its clear text on a separate sheet, f. 141 (views 5-6). Origen de los datos: Ministerio de Cultura. No image is in this folder.

**Already known in clear; no solution is claimed.** Manuel Danvila printed the letter with the cipher passage in clear in 1898 (*Historia crítica y documentada de las Comunidades de Castilla*, vol. III = *Memorial Histórico Español* XXXVII, pp. 536-538), and the file has the clear text on its own sheet. This folder adds the key, taken from that text, and the transcription. The key passed a held-out test: 0.964 of the letters, against 0.259 for the best of 200 shuffled keys.

Mendoza governed the archbishopric of Toledo after the death of Cardinal Croy, Chièvres's nephew. During the revolt of the Comunidades he tells Chièvres in cipher who wants the see: the duke of the Infantado's opinion, the bishop of Zamora's attempts, the bishop of Córdoba's candidature.

## System

- Each sign stands for one letter. 31 signs give 18 letters, 4 are nulls (`key.tsv`).
- Vowels have most of the homophones: a, e, i, o and u have three signs each. The consonants have one each.
- i serves for i, j and y; u for u and v; c for c and ç; n for n and ñ. No word division, no code for words or names: *vuestra señoria* and *su magestad* are spelt out.
- The nulls often stand where the clear has a stroke between two sentences, and the null `8` between two l (*cava`l8l`ero*).
- f, m, p, d, q, h and x are used as signs with other values (f = a, p = e, m = e, d = u).

## Test

`verification/test-frozen/PROTOCOL.md` was written and hashed locally before any transcription; there is no public registration. The key comes from views 2 and 3 (1,720 signs; the majority value agrees with the alignment in 1,697 of 1,716). View 4 (370 signs) was held out and measured once.

| | accuracy on view 4 (1 - edit distance / length) |
|---|---|
| frozen key, copy A | 0.964 (13 edits on 361 letters) |
| frozen key, copy B | 0.964 |
| best of 200 shuffled keys | 0.259 (copy A), 0.265 (copy B) |

Limits:
- The analyst knew Danvila's text and had seen a small capture of view 4, where the signs cannot be told apart, before writing the protocol. The two copyists had seen neither the clear text nor the key.
- One amendment was made after the key was aligned and before view 4 was opened: "V. S." is spelt in full in the cipher, so it was expanded in the clear text, once in the held-out part (`AMENDMENT-1.txt`).
- Of the 13 edits, 6 are altered signs in line v4.04, which look cancelled.

## Reading

`verification/check_key.py`: 2,090 signs, 493 words, 484 without a mark and 9 marked `[?]`. Four more words contain a sign without a value that the reading leaves out: *Castilla* (v2.08), *que* (v2.19), *governador* (v3.02) and *don* (v4.06). By the strict count 480 of 493 are sure (0.974). `reading/reading_es.md` has exactly the letters of `decryption.txt`; only word division, punctuation and spelling conventions are added.

The nine: *qui* for *muy* (q2 written for q1) and *deterqminado* (an overwritten q too many); *niinguna* (damaged paper, one sign unread); *duqe*, *convinies*, *tiepo*, *hazens* (a letter short); *en prior* for *el* (3 with a doubtful bar); *Flaldes* for *Flandes* (3 without its bar).

Where the two clear texts differ, the cipher says:

| place | cipher | sheet f. 141 | Danvila |
|---|---|---|---|
| esta … fuera de lo del arçobispado | *muy* | absent | absent |
| y esta … dexo en Alcala | *boz* | boz | vez |
| hara lo que … | *dize* | dize | dire |
| el duque … ha ofrecido | *se me* | de me | se me |
| ha de ser el, … hermano | *por ser* | unread | por ser |
| porque … pasava ya | *parece que* | unread | parece que |

## Transcription

- Cipher: two agents (same model), each from the images alone, by shape. They differ in 6 signs of 1,720 on views 2-3 and 9 of 370 on view 4. The published copy is A, unchanged; it was not corrected with the clear text.
- Images: screen captures of the PARES viewer at 100%, about 920 x 553 pixels each, bodies of signs 15-20 pixels. Not the original files. At v3.15 and v3.30 the last sign is cut by the edge.
- Clear text: one agent that saw only that sheet (`clear_text.txt`); Danvila's print, corrected on the page image, is the other witness.
- No person has checked any of this.

## Prior art, 24 December 2026

- This repository: the piece is in `research/pares_ags/hits.jsonl` and `screen_ranked.tsv` (Daniel Bourdeau's PARES sweeps), with no target and no key. No open pull request or issue on it. `docs/keys.json` has no key for Mendoza of Toledo or Chièvres; the keys of `lopehurtado1520` and `adrian1520` are different systems.
- Cryptiana, pages spanish, spanish2 and spanish2C: neither the letter nor its key.
- DECODE, public list: "Chievres" none; "Mendoza" 31 records, first 20 seen, all Lope Hurtado de Mendoza; "Simancas" 23 records, first 20 seen, none of these years. The shelfmark search was not selective: inconclusive.
- Two web searches: nothing on this letter's key.
- **Not consulted:** Kolosova's thesis (2017) and book (2024) on the ciphers of 1521-1527, Bergenroth, Alcocer. HCPortal's AI register (saved copy, searched in the review of #3472) has only letters of Lope Hurtado de Mendoza.

## Leads

- Mendoza says he wrote in cipher or clear "por otras". Other letters of his to Chièvres or Charles V in 1521 should be tried with this key.
