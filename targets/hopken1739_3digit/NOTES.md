# Höpken and Carlson (Constantinople), postscript of 17/28 February 1739 in a three-digit cipher (Riksarkivet R0003592 image 265; catalogue 2241, part)

Status: read (10 Dec 2026, round-33 review), under the short-text floor: 24 of 26 cipher words read from the letter key
rebuilt from the page, 2 holes (code groups 168 and 105). Key recovered from ciphertext-only.

Riksarkivet, Diplomatica Turcica, SE/RA/2119/2119.1/I/9/23 (Brev till Kanslikollegium 1738-1741; image series R0003592,
522 images; manifest `https://lbiiif.riksarkivet.se/arkis!R0003592/manifest`), image 265: a postscript headed in a later
hand "Hör till Höpkens o. Carlsons dep. 17/28 Febr. 1739", continued in clear on image 266. Carl Fredrik von Höpken and
Edvard Carlson, Swedish envoys at the Porte, to the Chancery College. Catalogue 2241 covers the whole volume.

**Contributed by Viktor Kvant (GitHub Precatio, ORCID 0009-0005-3886-6007, Tydverk), PR #1706 and issue #1707,
10 Dec 2026**, with AI agents, as "System 2" of `targets/hopken1739_2241`. Split from that folder at the round-33 review
(one key, one folder): this cipher has three-digit numbers 100-181 and shares nothing with the four-digit code of image
37 and of the other Höpken-Carlson targets (`hopken1735`, `hopken1739`, `hopken1740`, `hopken1740_code3`). His files
moved here unchanged: `transcription_img265.txt`, `decryption_img265.txt`, `key_sys2.tsv`, `reading_img265.tsv`,
`blind_pass1_img265_reader_a.txt`, `blind_pass1_img265_reader_b.txt`; `reading.md` is section 1 of his reading file,
unchanged. His `verify_replay.py` stays in `hopken1739_2241` and now reads these files from here. Added at the review:
`reading_marked.txt`, `translation_en.txt`, this file and `profile.json`.

## The cipher

Three-digit numbers for letters, not in alphabetical order: 100 t, 103 f, 104 h, 106 b, 108 n, 111 g, 115 p, 116 d,
119 o, 121 i/j, 123 r, 125 l, 135 e, 140 k, 152 m, 154 a, 155 s, 181 u/v/w. An overbar doubles the letter (100̄ tt,
108̄ nn, 115̄ pp); a ring over 154 gives å, a double tick over 154, 119, 181 gives ä, ö, y. Words are spaced. Two groups,
168 and 105, occur once each and have no value: they are read here as holes.

## Reading (cipher words in ⟦ ⟧)

> ... och har han låtit oss förstå at om ⟦[?Sverige] begynner någet⟧, så kan man ⟦räkna på en konfederation i
> [?Polen]⟧, som lär då taga samma mesures. Eljest har han confirmerat at ⟦Ryssarne förlorat⟧ ansenl: ⟦detta kriget⟧,
> ... och påstår han at ifrån ⟦början⟧ hafwa ⟦de wist mist ett hundra tiugu tusen man⟧, och det af ⟦de bästa⟧ och
> ⟦gamle triupperne⟧.

"... and he has given us to understand that if [?Sweden] begins anything, one can count on a confederation in
[?Poland], which will then take the same measures. He has also confirmed that the Russians have lost considerably in
this war ... and he asserts that since the beginning they have certainly lost a hundred and twenty thousand men, and that
of the best and old troops." The informant is the Polish stolnik and colonel Gurowski, named in clear.

## Count

26 cipher words (`reading_img265.tsv`), 24 read from `key_sys2.tsv`, 2 holes (168, 105). 24 of 26 = 92.3%: read under
the short-text floor (README Conventions, 19 Nov 2026: under 40 cipher words, at most 2 holes). The clear text of the
postscript is Kvant's transcription; it is not counted and was not checked word by word here.

## Checked at the review (round 33, 10 Dec 2026)

- The eight cipher runs re-read on the Riksarkivet image (2400 px wide, zoomed): every group agrees with
  `transcription_img265.txt`. The third group of "tiugu" (R6) has the looped 8 of this hand: 181, as transcribed.
- Image 266 (the continuation) is clear; image 263 is a clear despatch. The postscript has no other cipher.
- `targets/hopken1739_2241/verify_replay.py` (reading these files): 0 mismatches.
- The key was fitted to the text it reads (121 groups); there is no held-out passage. What supports it: a simple
  substitution with 18 values giving long Swedish words that fit the clear context. Validation: too short.
- Prior art: none known (catalogue 2241 vetting, 6 Nov 2026; no gloss on the page).

## Transcription doubts

- third group of "tiugu" (R6) - read: 181; checked: image, decode, transcription; looped 8 like the 8 of 181 elsewhere on
  the page; both blind readers; 121 would give "tiigu".
- 152 in "man" (R6, last word) - read: 152; checked: image, decode, transcription; the 2 is written over another stroke;
  152 = m gives "man" after "tusen".
- 154" in "bästa" (R7, token 4) - read: 154" (ä); checked: image, decode (a third reader, an AI, 14 Dec 2026, issue 2419); it
  sees one curved hook rather than two ticks; 154" and the single-hook form are both ä in key_sys2.tsv, so the decode
  does not change. Not checked against the scan here.
- none further: the two blind readers agree on all 121 groups (the third reader, 14 Dec 2026, differs only at the hook
  above).

## Independent check (issue 2419, 14 Dec 2026)

minimumnz, with Gemini 4 Neon (Medium) as an AI tool, made a blind transcription of all 121 groups of the eight runs from the Riksarkivet image R0003592_00265 and decoded it with key_sys2.tsv: every base code agrees (121/121). The figures were recounted here from transcription_img265.txt: 121 groups, 4 overbars, 2 rings, 6 tick marks, the same as the issue. The reading (24 of 26 words, 168 and 105 open) does not change. No person checked the scans; the scan itself was not opened here.

## Remaining gaps

- code groups 168 (read [?Sverige]) and 105 (read [?Polen]), one each - blocker: no-key-material; no key for this
  three-digit cipher is known on DECODE, in print or among the Höpken-Carlson keys; the other images of volume I/9/23
  were not searched for further passages in it

## Escalation

- [x] siblings: images 263, 264 and 266 opened (despatch and clear continuation); the four-digit code of the volume is a different system
- [x] clear-pages: the clear text of the postscript gives the context (Gurowski, Poland); no decipherment on the page
- [x] known-keys: the Höpken-Carlson four-digit keys (hopken1735, hopken1739, hopken1740, hopken1740_code3) do not cover 100-181
- [x] print: catalogue 2241 vetting found no edition or decipherment; nothing further found
- [x] key-rebuild: every letter group of the page has a value; 168 and 105 occur once each
- [n/a] retry: the two code groups are the only unread signs; nothing on the page narrows them further
