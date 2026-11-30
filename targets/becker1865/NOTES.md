# becker1865: statutes of a schoolgirls' club in a private sign cipher, Darmstadt 1865 (catalogue 611)

Status: read in part by the README word rule (100 of 106 words sure, 94.3 %, just under the 95 % bar); every word
reads as German by sense (106 of 106: 100 sure, 5 probable, 1 restored, 0 unresolved). Of the six holes, three are t/T
confusions of the frozen transcription that the image corrects (103 of 106, 97.2 %, once corrected) and three are the
writer's slips. Key recovered from the ciphertext, frozen and validated once on a
held-out passage (lex 0.8533 against a best control of 0.4348).

Contributed by Brice Dudout (Europe chiffrée, https://bdudout.github.io/europe-chiffree/), with Claude Opus 5.5 agents.
Photographs: **Werner Neidhardt (HfV, Hessische familiengeschichtliche Vereinigung)**.

## Source and images
Stadtarchiv Darmstadt, Bestand 45/57 (Landsberg, Erika), Nr. 23. Finding aid (Archivportal-D
https://www.archivportal-d.de/item/ZRO6NRWGV5FM4G2AZKCBPPO3RF5BYSDX): "Marie Becker, geb. Maurer (1828-1897) an sonstige
Bekannte - 1 Brief. Enthält: Brief in Geheimschrift". Not digitised.
Two photographs (right page and left page of one bifolium) taken in the Stadtarchiv reading room by Werner Neidhardt
(HfV) and sent to Brice Dudout on 30 Nov 2026. No written conditions came with them; their reuse for this item has not
yet been confirmed with him, so **no image or derivative is included in this repository**. Cite the piece as
"Stadtarchiv Darmstadt, Best. 45/57 (Landsberg) Nr. 23; photographs Werner Neidhardt (HfV)".

## What the document is (catalogue correction)
Not a letter: the playful **statutes ("Statuten") of a schoolgirls' club**, §§ 1-6, followed by the names of its
seven members (Karoline Brodrück, Wilhelmine Schleiermacher, Charlotte Ewald, Elisabeth Locher, Wilhelmine Becker,
Auguste Becker, Sophie von Zabern). Right page: "1865" in pencil, a violet "MB" monogram, the title underlined, §§ 1-5;
left page: the same monogram, the end of § 5, § 6 and the eight indented lines of names. Suggested catalogue entry 611:
title "Statutes of a schoolgirls' club in a private sign cipher, signed by seven members (Wilhelmine and Auguste Becker,
Wilhelmine Schleiermacher, Sophie von Zabern ...)", 1865, German, correspondents "none (club statutes)".

## The system
Simple substitution of German letters by about 25 signs, with a few homophones; a comma after every word, "=" as a
line-end hyphen, numbers (25, 50) and paragraph marks in clear; the umlaut sits on the base sign (ä, ö, ü).
e = dot; n = "oo"; l = "o"; m = "ooo" (the small cursive o's are written in separate groups of 1, 2 or 3, each group one
sign); s = t (z = 6, ß = "sz"); t = double-barred T; a = +; u = round O (and a thick circle); d = looped l; b = v;
h = n (and once a); r = r; c = e; g = 8; i = dash; v = empty square; w = barred square; f = barred l; o = c; k = triangle
(and an angular v); p = λ. Key: `verification/key_v1.tsv` (sign codes as in the transcription).

## Held-out test v1 (tools/holdout, #1014 convention)
Pre-registration hashed before any transcription or key (`dudout/PREREG.md`, in French, SHA-256 6e873b48...03724,
`dudout/PREREG.sha256`). Training: right page R01-R20 and the names V11-V18; held-out: left page V01-V10 (end of § 5
and § 6), never deciphered before the measure. Manifest `verification/MANIFEST_v1.sha256`, SHA-256
d40a0cebf64ca2818d0cb9b132b2bb52054b2c7433e3e376dd094523f8f4ecbf, frozen 2026-11-30 09:45:16 UTC, posted on issue
#1023 at 09:46:31 UTC (https://github.com/dbourdeau/cyphersolver/issues/1023#issuecomment-7274667442, not edited).
Measured once with `tools/holdout/measure.py`, metric lex (lexicon = `lang/lexicons/de.json.gz` of this repository,
flattened, `verification/lexicon_de_v1.txt`), min_word 3 (fixed on the training portion only), 200 controls, seed
18651130:

**lex 0.8533, best of 200 controls 0.4348 (mean 0.2363, z = 7.64, 0/200 at or above): VALIDATED** (bar 0.85 and best +
0.30). `verification/RESULT_v1.json`.

Declared deviations:
1. The held-out passage has 184 cipher signs (31 words), under 300 characters but over 150 groups (README: "300 cipher
   characters or 150 groups where the document allows it"; the whole piece has 682 signs). The 95 % rule is applied to
   the whole piece.
2. The division of the runs of small o's into groups was found after the first blind transcription; both transcribers
   made a second blind pass (`dudout/TRANSCR-A2.txt`, `dudout/TRANSCR-B2.txt`), identical but for one group on V16.
   The prereg was not changed; the frozen transcription is that second pass, arbitrated.
3. Three t/T confusions in the training transcription (R02, R05, R07) were left as frozen (see the reading); no effect
   on the held-out portion.

## The reading
`dudout/reading.md`: German text. `dudout/translation.md`: English translation, notation, and the six words that are not sure with their reasons.
`dudout/decryption_v1.txt`: the unedited output of the frozen key, line by line (`dudout/decode.py`).
No taking offence; secrets among members punished by 25 "strokes", murder and theft by 50; no rudeness, moods or dirt;
nobody comes to school unwashed, uncombed, unrested or without provisions; everyone sheds her faults, tolerance is
required; whoever does not keep these laws is expelled from the club.

| | words | share |
|---|---|---|
| sure | 100 | 94.3 % |
| probable | 5 | |
| restored | 1 | |
| unresolved | 0 | |
| **read by sense** | **106 / 106** | **100 %** |

## Prior work checked (30 Nov 2026)
This repository: catalogue entry 611 only (vetting of 2 Nov 2026: no edition, no cipher study); nothing in
`research/leads.json`, `targets/`, issues or pull requests ("Becker", "Darmstadt", "Landsberg"). Two web searches:
the Landsberg holding is described on Archivportal-D/DDB; no edition or decipherment of this piece.

## Transcription doubts
Two blind transcriptions by two independent model agents, A on cut lines and B on the original photographs; raw
agreement 861/903 signs (95.4 %) before arbitration on the image.
- t/T (R02, last sign of "leicht") - read: t as frozen (decode "leichs"); checked: image, decode, transcription (A and B); the image shows two bars (T); kept as frozen, reading [?leicht].
- t/T (R05, "unter-") - read: t as frozen (decode "unser"); checked: image, decode, transcription; reading [?untereinander].
- T/t (R07, "großes") - read: T (arbitrated against B's t; decode "grotzes"); checked: image, decode, transcription; with B's t the word is "groszes"; reading [?großes].
- o-group (V16, "Wilhelmine") - read: "o ooo" (A) against "o ovo" (B); checked: image, decode, transcription; as on V13, the same name.
- comma mark (V01, "unverproviantirt") - read: one word; checked: image, decode, transcription; a low mark read as a comma by one transcriber.
- V@ (V17, first two signs of "Auguste") - read: V @ as frozen (decode "kuguste"); checked: decode, transcription (A and B agree); not re-examined on the image after the measure; reading [?Auguste].
- W fused into Q (several lines) - read: Q (barred square = w); checked: image, transcription; the number of bars varies, no other value is in play.
- s omitted (V02, "erscheinen") and r for s (V04, "als") - read: as written; checked: image, decode; writer's slips, not transcription errors.

## Remaining gaps
- V17 "Kuguste" for Auguste: whether the triangle stands for A here or is a slip - blocker: not-attempted; a look at the sign enlarged settles it.
- Identification of the seven members and of the "MB" monogram (Becker, Schleiermacher, Ewald, Locher, von Zabern, Brodrück families, Darmstadt about 1865) - blocker: not-attempted.

## Escalation
- [x] siblings: the finding aid lists one item; the rest of Bestand 45/57 is not opened.
- [x] clear-pages: no clear copy with the piece.
- [n/a] known-keys: a private sign alphabet.
- [ ] print: no print searched beyond two web searches.
- [x] key-rebuild: key from the training portion only, frozen, validated on the held-out portion.
- [n/a] retry: validated on the first measure.
