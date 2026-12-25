# A third letter in the tocht1676 code: States General to Van der Tocht, The Hague, 2 April 1677

Nationaal Archief, Staten-Generaal, NL-HaNA 1.01.02 inv. 3965 (secret minutes, 1677), scans 3 (right page) and 4 (left page).
Draft in the registry hand, headed "Heere van der Tocht, 2e April 1677", from the Greffier (for the deputies for foreign affairs
of the States General) to Jacob van der Tocht, envoy to the Elector of Brandenburg. Three passages of the draft are underlined;
the same three passages are written in cipher in the margin beside them (33, 98 and 105 groups as copied, 236 in all). The
underlined draft is the plain text of the time for each cipher passage. The clear text is therefore already known; what this
folder adds is the alignment and the key values it gives.

Images: 1,100 px wide copies fetched from the Nationaal Archief IIIF service on 25 Dec 2026 (one stream, slow). They are not in
this folder. A larger image could change single groups; the copies below should be checked on the full-size scans.

Credit: the key it is tested against is Craig Vander Galien's (`../vandergalien/key.json`), with Muthana03's values for
lead 7274 (`research/tocht7274_2026-12-20_Muthana03/key7274.tsv`) and Brice Dudout's inv. 270 table v4
(`research/dudout_leads_2026-12-09_tamis/working/a1-vandertocht1676/TABLE-CLE-v4.tsv`). Lead found in the Nationaal Archief
sweep of 24-25 Dec 2026 (Brice Dudout, with AI agents).

## What the pair shows

- **Same code as tocht1676.** Word codes and letter values of the inv. 270 key read this letter: 424 van, 133 and BB the
  Elector, CC the Electress, X Van der Tocht (here the address "U. Wel Ed. Gestr."), 385 ende, 417 soude, 398 in, 412 op,
  421 te, 423 tot, 426 voor, 391 haer, 425 vande, and the one- and two-digit letter groups. Of the 61 words that are not
  titles (`words.tsv`), 44 decode exactly with the key as published, 1 differs only in spelling, 10 are short of one or more
  values, 3 differ, and in 3 the clear word itself is uncertain.
- **Measure (frozen and timestamped before the run, one run; `verification/`).** Character agreement between the published
  key's decode and the underlined clear text, over the three passages, titles left out: **0.810**. Controls (1,000 keys
  with values shuffled inside each class): median 0.241, best 0.276. The criterion fixed before the run was score >= 0.85
  and >= best control + 0.30. The second condition is met (0.810 against 0.576); **the first is not, so by the protocol the
  test fails** and the identity of the code is stated as an analysis, not as a validated result. Most of the shortfall is
  groups the key does not hold (4, 18, 56, 80, 86, 318, 407, 430), which the protocol counts as errors.
- **Values this pair gives** (`key_1677.tsv`: each group, its value here, the words, the published value):
  - not in K1 or key7274: 4 = q (*bequaemste*), 18 = x (*excuseren*), 80 = w (*wegen*, *wysen*), 86 = p (*transport*,
    *personen*), 56 = i (*iachten*), 407 = mogen, 430 = werden (twice), 318 = heeren (once; the clear word is uncertain).
    Of these, Dudout's v4 already has 407 mogen (sure), 56 i and "06" p (probable; he writes the double-loop sign as 0, so
    06 is 86), "00" e/l/w (one of its w is probably 80), and 430 as *wierde / woorde* (probable).
  - 6 = l in *beleefste* and *selve*, as in K1; key7274 reads 6 = d in one place (P11, where the sign may be b). The v4
    table gives 6 = l / d. This pair supports l.
  - 384 = een three times in the published key; here it stands once where the clear has *ende* (P2, "bequaemste 384
    beleefste") and twice as *een*. This could be a misreading of 385 (ende) on the small image; it is left as found.
  - 417 = soude, against K1 *souden*: the same code (v4: souden / soude).
- **Words of the clear text the cipher settles.** The blind copy of the draft read "ofte werden *gebracht*"; the cipher
  spells 74.22.32.20.76.75.63.27 = g-e-v-e-r-g-h-t with the published key, so the draft probably reads *geverght*
  ("demanded"), which a second look at the image supports. The blind copy read "ofte *soldaten*" in P3, marked doubtful;
  the cipher has the single word code 318, which in the alphabetical word list falls just after 317 = heer, so *heeren*
  is likelier. The word before it (336 with small superscript letters, *Princ...* in v4) was not read by either copy and is
  left open. These two corrections are analysis, not measured.

## Reading of the three passages (draft text, cipher in the margin)

P1 (scan 3 right, margin of the first underlined passage): *het defroyement van syne Churf. Dt., syne gemalinne ende gevolch
in iachten* (the draft: "ende iachten").

P2: *van wegen syne Churf. Dt. U. Wel Ed. Gestr. soude mogen voorcomen ofte werden {geverght}, 't selve alsdan op de beste,
bequaemste ende beleefste maeniere te excuseren ende vande handt te wysen.*

P3: *de suite ofte het gevolch van eenighe ‹336› ofte {heeren}, de welcke tot transport ende commoditeyt van haer personen met
een van 's landts iachten werden geaccommodeert.*

Sense: the Elector of Brandenburg had asked (Van der Tocht's letters of 20 and 24 March 1677) that the States pay the costs of
the Elector, the Electress and their train and lend them yachts. The deputies find this a matter of great consequence; Van der
Tocht is to excuse it in the best and most courteous way if it is raised on the Elector's behalf; the States are not used to
providing for the suite of persons carried in one of the country's yachts. (Summary of the draft as read; the unread words of
the draft are not filled in.)

## Second copy of the clear text

Two AI copyists worked from the images without seeing each other's sheet, the cipher or the key: one copied the cipher groups
(`blind_copy_cipher_fr.txt`), one the whole draft with the underlining (`blind_copy_clear_fr.txt`; both notes in French). The
frozen texts of the measure come from these copies alone. The draft was then compared with the protocol author's own reading
of the underlined passages: **5 disagreements**, all in P2-P3: *gebracht / geverght*, *[...] / eenige*, *[...]* (the word
before *ofte*, still unread), *soldaten / heeren*, *persoons / personen*. Each was looked at again on the image; *eenige*
and *personen* agree with the cipher, *geverght* and *heeren* remain probable and are marked { } above, and the fifth is left
open. The frozen files were not changed.

## Files

- `words.tsv`: the 65 words of the three passages, their groups, the published key's decode, and the status of each.
- `key_1677.tsv`: the 89 distinct groups, with the value this pair gives and the published value.
- `verification/`: `PROTOCOL.md`, `measure.py`, the frozen `cipher_frozen.txt` and `clear_frozen.txt`, byte-identical copies
  of the three key files as on origin/main 10198021fe0 (so that `MANIFEST.sha256` checks), the RFC 3161 request and reply
  (`MANIFEST.sha256.tsq`, `.tsr`, freetsa.org, 24 Dec 2026 23:47:41 UTC) and `RESULT.txt`. Run `python3 measure.py` from
  `verification/`.
- `align.py` and `derive.py` (run from this folder) rebuild `words.tsv` and `key_1677.tsv` from `words.txt`. They describe the
  pair after the measure and are not part of it.

## Limits

- Images of 1,100 px only; one copy of the cipher; several groups doubtful (listed in the copy's notes).
- The word segmentation in `words.txt` was made by hand after the measure, knowing the key.
- Prior art: inv. 3965 and this letter are not in `catalogue.json`, `research/leads.json`, any `targets/*/NOTES.md`, open or
  closed PRs or issues (searched 25 Dec 2026). DECODE and printed editions of the States General resolutions were not searched
  for this letter.
