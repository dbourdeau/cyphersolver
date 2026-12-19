# Carlotti telegrams, Petrograd to Rome, May 1917 (PAAA RZ 202/22358; catalogue 10799-10814)

Data sent by Vincent Johansson (GitHub OrjanLax345, AI-assisted, as he states) in issues #2656 and #2669, copied from
his repository at commit 570e66e (`02_historical_cryptanalysis/wwi_ciphers_wave7/data/`). Data files only; no code from
that repository is run here.

- `wave7_131_codebook_entries.tsv`: 131 code values (61 of book CB1 from cat. 10804, 33 of CB2 and 37 of CB3 from
  cat. 10813), aligned with the printed plaintexts in *I Documenti Diplomatici Italiani*, 5th series, vol. VIII, docs.
  90 and 95. Positions are exact 0-based indexes over the code groups of the ww1ciphers.com transcripts (339 of 339
  checked, 18 Dec 2026). The data drop the transcripts' footnote marks (a superscript "2" that sticks to a group on the
  page, as in `2182` for 218 in 10813 and `208822` for 20882 in 10807); they are not line numbers and not groups.
- `wave7_4in5_regrouped.txt`: the Russian messages 10800 and 10802 and the Turkish 10814 regrouped as 4-figure groups.

Checked here (18 Dec 2026): the regrouping of 10800 (90 groups after 55555, 450 figures, 112 four-figure groups and the
remainder 93) and of 10814 (12 groups, 15 four-figure groups) is figure for figure the ww1ciphers transcript; the repeat
40946 14346 40946 of 10802 is in the transcript; in 10813, 22540 occurs 15 times, 11222 and 15315 12 times each, as the
table says. Not checked: the codebook values against the DDI text (only 19673 = maggio was checked, in the #2656 review),
the three-book split of 10813 and the switch in 10807 (both checked since, below).

The 1053 groups of the 10813 header against his 1,055: his count is of whitespace tokens of the transcript, of which two
have no figure (`d`, `§§`).

`sortie01_structural_proof.md` and `.json` (Vincent Johansson, pull request #2703, merged 18 Dec 2026) test the two
claims left open above. Rebuilt here (18 Dec 2026) from his `wave7_ciphertexts.json`, which is the ww1ciphers transcript
with the footnote marks removed: the three-book split of 10813 reproduces (segments of 54, 244 and 757 tokens; CB1
hits 0/0/0, CB2 1/78/1, CB3 0/0/160), and a control strengthens it (any 54-group stretch of a CB1 dispatch shares 8-14
codes with the other nine, 10813 segment 1 shares none). The switch in 10807 is withdrawn: the fixed-tail p of 0.0045
becomes 0.072 once all gaps are scanned, so it is not significant. The nine-dispatch CB1 coverage table reproduces.

Status: research data, not a target. A target folder (`carlotti1917`, in progress) makes sense once the CB1 values are
used to read the nine unpublished Carlotti dispatches (10803, 10805-10809, 10810-10812); his own skeletons cover 13-17%.
