# Lead 2253 split by cipher system (3 Dec 2026)

Not an archive sweep. Lead 2253 (Brice Dudout, 4 Nov 2026, issue #254: letters of the Count of Monterrey, the
Constable of Castile and Francisco de Borja to the Duke of Villahermosa, BNE Mss/2408-2409) covered four cipher
systems. It was closed `partly_read` on 6 Nov 2026 with the note "By the one-key rule the rest should go back as four
leads, one per system, carrying only the letters with no clear". One system, Monterrey's Brussels cipher of 1674, is
worked in `targets/monterrey1674` (Andrew Beling, PR #1199). The other three are re-issued here as leads, by decision
of Daniel Bourdeau, 3 Dec 2026, at the integration of PR #1199.

The rows were written by the maintainers' agent (Claude Opus 5.5) from lead 2253's own fields (folio note, status,
vetting); nothing was looked at again for them, and none is vetted. Folios and group counts are the rough figures of
the 4 Nov 2026 thumbnail pass. The finder of lead 2253 is kept as the source of each row. `candidates.json` was merged
into `research/leads.json` with `research/archive_sweep_2026-10/merge.py --write` (ids 3981-3983).

| Lead | System | Material with a period clear | Ciphered with no clear seen |
|---|---|---|---|
| 3981 | Constable of Castile, Madrid 1673-75 (1-2 digit numbers with vowel-consonant digraphs) | translation of 11 Sep 1675, vol. 1 f. 118 | vol. 1 f. 50; vol. 2 ff. 66, 79, 100-101, 107, 113-114 and two long runs; about 3,000-4,000 groups |
| 3982 | Monterrey, Madrid/Aranjuez 1675 (numbers with written syllables) | 8 May 1675, clear in the margin, f. 139v | ff. 147-149, about 700 groups |
| 3983 | Francisco de Borja, Madrid 1673 and 1679 (dotted numbers with a nomenclator in thousands) | marginal glosses on part of the 1679 blocks (about 15-30 %) | vol. 2 ff. 1-3 (20 Dec 1673), vol. 1 ff. 375-377 (1679); about 1,300 groups |

Duplicates: `known.py` on "Mss/2408", "Constable" and "Borja" (3 Dec 2026) finds only lead 2253 and
`targets/monterrey1674` for this volume. Lead 2253 stays closed; its note was amended through
`docs/_check_catalogue.py --close` to point to these three ids and to `targets/monterrey1674`.

What is left: vols. 3-8 of the series (Mss/2410-2415) are unchecked and may hold more of these ciphers or their
translations.
