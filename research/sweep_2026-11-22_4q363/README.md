# Two unresolved readings in 4Q363

Oliveiro published a decipherment of the Hebrew Cryptic B manuscripts in *Dead Sea Discoveries*. The project's earlier Hebrew survey already records that work. These leads identify two remaining problems in the author's transcription. The numeric year is a sorting estimate for the Second Temple period. [Published edition](https://doi.org/10.1163/15685179-bja10074)

- **Fragment 3, line 2.** Two consecutive signs between mem and nun remain unread. The line above repeats a phrase on fragment 1, which supplies examples of the same hand. Use the repeated line to calibrate comparisons before testing the lower line. [Target photograph](https://www.deadseascrolls.org.il/explore-the-archive/image/B-475159) · [Fragment 1 comparison](https://www.deadseascrolls.org.il/explore-the-archive/image/B-475151)
- **Fragment 6, line 1.** A damaged zigzag is the edition's sole tentative example of zayin. The missing lower portion limits identification. Record which surviving strokes favor each candidate and whether the identification can be narrowed. [Target photograph](https://www.deadseascrolls.org.il/explore-the-archive/image/B-475171)

The photographs are individual rectos. Their numbering agrees with sections 5.2.3 and 5.2.6 of the edition and with the [IAA group photograph](https://www.deadseascrolls.org.il/explore-the-archive/image/B-496249).

## Blind shape checks on leads 3873 and 3874 (27 and 29 Nov 2026, after the merge of PR #867)

Brice Dudout (with Claude), comments on PR #867 (27 Nov 2026, https://github.com/dbourdeau/cyphersolver/issues/867)
and PR #868 (29 Nov 2026, https://github.com/dbourdeau/cyphersolver/issues/868, which repeats this plate). [contributor's
report, not checked here: no plate, crop or answer file is in the repository.]

Plate 2 of a blind shape check on the infrared images of IAA plate 364 (4Q363), 924 nm (SQE API and IAA IIIF;
photographs by Shai Halevi, Leon Levy DSS Digital Library, IAA; used for private study, nothing shared). The reader,
Brice Dudout, does not read Hebrew or Cryptic B; for each question he saw one framed sign and picked the closest shape
among options, each option one letter shown by secure examples of the same hand placed by Oliveiro's transcription
(DSD 33, 2026), with no letter names. Selection rule hashed before any thumbnail existed (sha256 `bf0b36e1…`, amendment
1 `6657ff3e…` written before the plate was rebuilt: control K3 lost its samekh option); three hidden controls (mem, tav,
nun), 3/3 right; answers sha256 `55a948ea…`.

| lead | sign | options shown | answer | outcome (contributor's wording) |
|---|---|---|---|---|
| 3874 | frag. 6 l. 1, last sign on the left (Oliveiro's uncertain zayin) | mem · shin · he | none of these | weak support that the sign is not one of the known letters of this hand, so zayin stays possible; no letter ruled in |
| 3873 | frag. 3 l. 2, first of the two unread signs after the initial mem | samekh · he · tav | unreadable | no change; on the colour and raking-light images both signs lie under a flake of leather; the first keeps only a hook at the top and a dot at the foot, the second a single dot (no question asked on it) |

These are shape opinions by a non-specialist and make no claim to a new reading; no person who reads Hebrew has checked
the plates. Both leads stay open; the result is noted in their `status` in `research/leads.json`.
