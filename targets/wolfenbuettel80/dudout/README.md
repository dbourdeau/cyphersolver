# wolfenbuettel80, further cipher annotations in HAB Cod. Guelf. 80.4 Aug. 8° (Brice Dudout, 2 Dec 2026)

Status: transcription and one failed holdout test; no reading claimed (post hoc reading with Daniel Bourdeau's key, about 45 % of the new cipher words).

A visual sweep of the whole volume (HAB images, CC BY-SA; no image in this folder) found cipher annotations on images
not cited in the target: 00060, 00116, 00159, 00161, 00164, 00203, 00205, plus most of 00155 (f. 74r, about 30 groups
beyond the three in the target).

## Blind transcription
One transcriber (an AI agent) worked from shape labels only, using the target's sign labels (`transcription/GUIDE-ETIQUETTES.md`),
without seeing images 00219/00220 or the target's notes: `transcription/AVEUGLE-A.tsv`, 81 groups, 323 signs, one
pass (no second pass yet). Hashes: `GEL-TRANSCRIPTION.sha256`.

## Holdout test (one run, failed)
`prereg/PREREG.md` (in French, as frozen) fixes the reserved portion, the metric and the criterion (agreement ≥ 0.85
and ≥ best of 200 permuted keys + 0.30). The manifest `prereg/MANIFESTE-GEL.txt` was time-stamped by RFC 3161 (freetsa,
2 Dec 2026 08:42:25 GMT: `gel.tsq`, `gel.tsr`) and then measured once (`prereg/MESURE-UNIQUE-20261202-0842.out`,
`RESULTAT-MESURE.md`) on 59 groups, 267 signs (short of 300: all the new cipher there is).
- The target's `key.tsv` (KD): 0.539 against a best of 0.330 among 200 permuted keys. It fails the criterion, so it is
  not validated by this protocol. Likely causes, found after the run: transcription confusions (6/B, K/E/4), signs
  outside the label guide counted wrong, abbreviations cut into groups.
- The alphabet on f. 104r (image 00219, KA): 0.019, which confirms the target's note that it is not the key of these annotations.

## Post hoc reading with the target's key (credited to Daniel Bourdeau's key)
`FICHE-LECTURE.md` (French). Main points:
- 00155 is a German recipe: *so du wilst einen … groschen der do rot ist worden weis machen so nim …*, whitening a coin that has turned red.
- 00155 middle: *Dem vitriol* (followed in clear by *der rechte lapis philosophorum*).
- 00161: *lapis philosopho[rum]*.
- 00116, margin: *Barnas: oleum vitri[oli]* (compare 00164 in clear, *Barnabam = aquafort*).
- 00164, margin: *antim-oni-um*.
- 00205: *et minii ana, sublima …*
The cipher hides mostly substance names (vitriol, antimony, minium, alum, the philosophers' stone); the procedures
stay in clear. Roughly 45 % of the new cipher words are read; 00060, 00159 and 00203 are mostly unread. A second
transcription pass is needed, mainly to separate 6 from B and K from E from 4.
