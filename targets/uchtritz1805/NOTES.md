# Emil Üchtritz's diary, entry of 28 May 1805: three cipher runs (SNA Bratislava, Amade-Üchtritz box 150; catalogue 5301)

Status: read (10 Dec 2026, round-33 review), under the short-text floor: 7 of 9 cipher words read from the rebuilt
alphabet, 2 holes (code groups 77 and 68). Key recovered from ciphertext-only.

Slovenský národný archív, Bratislava, Amade-Üchtritz family archive (Rodový archív Amade-Üchtritz), box 150: diary of
Emil von Üchtritz (1783-1841; Antal et al. 2023, sec. 3: later Saxon envoy to France and, from 1830, to Vienna),
October 1804 to August 1805, 123 pages, 27 with cipher (Antal et al. 2023). Only the
entry "Den 28ten May" is online, as the photograph in Eugen Antal, Pavol Marák, Pavol Zajac, Tünde Lengyelová and Diana
Duchoňová, "Encrypted Documents and Cipher Keys From the 18th and 19th Century in the Archives of Aristocratic Families
in Slovakia", HistoCrypt 2023, p. 4, fig. 10 (https://ecp.ep.liu.se/index.php/histocrypt/article/download/689/595); the
same photograph is in Antal and Marák, Tatra Mountains Math. Publ. 82 (2022), p. 74, fig. 9 (not opened here: the host is
refused by this session's network proxy). No image is committed except the site crop.

**Contributed by Viktor Kvant (GitHub Precatio, ORCID 0009-0005-3886-6007, Tydverk), PR #1701 and issue #1702,
10 Dec 2026**, with AI agents. His files are kept as sent: `README.md`, `KEY.md`, `SOURCES.md`, `transcription.txt`,
`blind_pass1_reader_a.txt`, `blind_pass1_reader_b.txt`, `key.tsv`, `decryption.txt`, `reading.tsv`, `reading.md`,
`relabel_checks.md`, `verify_replay.py`. Added at the review: `reading_marked.txt` (his reading with the cipher words
marked ⟦ ⟧ and the two code guesses as `[?x]`), `translation_en.txt`, this file and `profile.json`.

## The cipher

Two-digit numbers for letters, written run on, in alphabetical order: a 13, c 15, d 17, e 19, g 22, h 25, i 27, l 31,
m 33, n 35, r 43, s 44, t 47, u 50, z 57 (15 letters seen). A second e, 79 (unzertrennlich-79-r, Gen-79-ral). One
one-digit null, 8, inside "unzertrennlic-8-her". Two numbers above the alphabet occur once each with no value: 77 and 68.
Antal et al. (2023, sec. 2.2 and n. 9) report that one key in the Amade-Üchtritz archive is "a small (German)
nomenclator system, containing letter substitution and a few codes, which was used by Emil Üchtritz to encrypt parts of
his diary", and that homophones in these keys were commonly for vowels only. The key was not seen; the system described
here is what the 53 groups of this entry show.

## Reading

> Den 28ten May. Alles ist nun wieder auf dem alten Fuß; ich bin jetzt wieder ⟦[?ihr] unzertrennlicher Satellit⟧ und
> der ⟦General ladet⟧ ⟦mich [?zu] allen ihren⟧ Parthien ein. Heute haben wir eine sehr angenehme nach Braß gemacht.

"Everything is now back on the old footing; I am once again [?her] inseparable satellite, and the General invites me
[?to] all their outings. Today we made a very pleasant [outing] to Braß."

## Count

9 cipher words: unzertrennlicher, Satellit, General, ladet, mich, allen, ihren read from `key.tsv`; 77 and 68 are holes
(guessed from the grammar only: a possessive before a strong masculine adjective, and *einladen zu*). 7 of 9 = 77.8%.
Read under the short-text floor (README Conventions, 19 Nov 2026: under 40 cipher words, at most 2 holes).

## Checked at the review (round 33, 10 Dec 2026)

- Digits re-read on fig. 10 (the PDF's embedded image, 1910 x 1110 px, zoomed 2-5x): all three runs agree with
  `transcription.txt`. The two places read "79" show a stem with the hooked top this hand gives every 7 (27, 47, 57,
  77), then a 9; a 1 here has no hook. The 8 between 15 and 25 is clear. The clear words between runs 1 and 2 are
  "und der" (the catalogue note had "und die"), which agrees with "General".
- `verify_replay.py` rerun: 0 mismatches; `decryption.txt` is `key.tsv` applied to `transcription.txt`.
- The key was fitted to the text it reads; there is no held-out passage (no other cipher of the diary is online). What
  supports it: 15 values in strict alphabetical order (the contributor's figure 1/15! assumes random placement), long
  German words from a 53-group text, and the agreement with the archive key's description. Validation: too short.
- Prior art: HistoCrypt 2023 gives no reading and announces the diary for a future publication; a web search on
  10 Dec 2026 found none. Contamination: none found.
- key.tsv witness counts (19 = 6, 31 = 6, 35 = 5) are the contributor's as sent; the transcription has 19 ×7, 31 ×7,
  35 ×6. Counting note only; no value depends on it.

## Transcription doubts

- 79 (RUN1 groups 17, RUN2 group 4) - read: 79 (e); checked: image, decode, transcription; hooked 7 + 9 on fig. 10, both
  blind readers; a 19 here would also give e, so the reading does not depend on it.
- extra 1 in RUN1 (reader A, "825719") - read: absent; checked: image, decode, transcription; reader B and the figure
  show 8 2 5 7 9 with no further stem; without it the run splits as 8 (null) 25 h 79 e 43 r and gives
  "unzertrennlicher", with it the pairs after the null shift and the word breaks.
- 8 (RUN1 between 15 and 25) - read: 8, a null; checked: image, decode; clear loop-over-loop 8; 15 = c and 25 = h are
  fixed by "mich" (33 27 15 25).

## Remaining gaps

- code groups 77 and 68 (one each) - blocker: needs-physical-access; above the letter range, no other occurrence online;
  the Üchtritz key reported by Antal et al. (2023) is in the Amade-Üchtritz archive and not online

## Escalation

- [x] siblings: no other cipher page of the diary is online (27 cipher pages in box 150, Antal et al. 2023)
- [x] clear-pages: the clear words of the entry used for context; no decipherment on the page
- [x] known-keys: the archive's diary key is described in HistoCrypt 2023 but not published; no other key of the family online
- [x] print: HistoCrypt 2023 read; TMMP 82 (2022) reproduces the same photograph (host refused here); no reading in print found
- [x] key-rebuild: all letter values of the entry recovered; 77 and 68 occur once each and nothing narrows them
- [n/a] retry: the two code groups are the only unread signs; no further material to retry them against
