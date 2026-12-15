# Held-out test of the merged key on the 1758 letters (10 Dec 2026): passed narrowly; well clear of the controls

The key tested is `key/key.tsv` exactly as merged (round 31; SHA-256 ac63a573...6495), unchanged. The 1758 letters
(22PO/A/4: Moras to Pérou, 15 May 1758, ff. 75r-78v; Massiac to Pérou, 12 June 1758, f. 91r; catalogue 7109, 7110)
were not used to build it, and no period decipherment of them is known, so the measure needs no reference text. This
test is not in the `tools/holdout` file format; the order of events rests on the RFC 3161 stamp below.

- Plan: `frozen/PREREG_1758.md` (measure, pass mark, controls, what was seen before). Measure `frozen/measure.py`: share
  of decoded letters covered by French words of 5+ letters that span a boundary between two code values (a word inside
  one value earns nothing, since whole-word values are words under any key), with `frozen/dict_fr.txt` (built by
  `frozen/build_dict.py` from Plantet's two Barbary volumes, minus the 1757-58 Moras/Massiac/Dey letters, and the two
  period decipherments of 1774-75). Pass: S >= 0.20 and above the best of 1,000 value-shuffled keys and of 1,000
  order shuffles. A first version of the measure (any 4-letter word) was rejected during calibration on the 1775
  letters because shuffled keys scored as high as the true key (`frozen/calibration.txt`).
- Transcription: `frozen/S_1758.txt` (settled from `frozen/A_1758.txt` and the blind `frozen/H_transcription.txt` by
  `frozen/settle.py`, before any decode); 737 groups, 621 firm and scored, 116 doubtful or a figure.
- Freeze: `frozen/MANIFEST.txt` lists the eleven files with their SHA-256; the manifest's SHA-256
  4d536c738174de6160a64d5e2d79c16658462fa9a9be47f017e8e2905532feee is the imprint of `frozen/MANIFEST.tsq` and of
  DigiCert's reply `frozen/MANIFEST_digicert.tsr`, time 10 Dec 2026 04:33:42 GMT. Verify:
  `cd frozen; grep -v '^#' MANIFEST.txt | shasum -a 256 -c` and
  `openssl ts -verify -in MANIFEST_digicert.tsr -data MANIFEST.txt -CAfile <system roots> -untrusted MANIFEST_digicert_chain.pem`
  (verified OK on 10 Dec 2026 against the macOS root store).
- Run once, 10 Dec 2026 04:33:52 GMT: `RESULT_1758.txt`, decode `DECODE_1758.txt`. `scripts/run_1758.sh` reruns it.

| | Scored groups | Coverage | S | Best value-shuffled key | Best order shuffle | Bar | Result |
|---|---|---|---|---|---|---|---|
| All firm groups | 621 | 0.916 | 0.216 | 0.138 (z 7.5) | 0.117 (z 10.5) | 0.20 | passed |
| Without the 31 groups seen before | 590 | 0.917 | 0.224 | 0.136 (z 7.9) | 0.110 (z 11.5) | (secondary) | above both |

The pass is narrow against the fixed bar (0.216 against 0.20) and wide against both controls. The bar was set before
any 1758 decode, on the 1775 letters the key was built from, by judgment rather than by a stated rule; a mark at the
midpoint between the in-sample scores (0.34-0.45) and the control maxima (0.10-0.15) would have been missed.
After the fact (independent check, not pre-registered): `CONTROLS_after_test.txt`, from `scripts/control_other_codes.py`,
runs the same frozen measure with five other French codes' keys on these groups (0.000-0.078) and with this key on four
other codes' texts (0.000-0.062); those codes' own keys score 0.10-0.41 on their own texts. The decode reads as
French sentences over all four Moras runs where the ink is legible and in Massiac's short run (`reading_1758.md`); the
faded f. 75r (lines 2-7) does not read. Seen before the plan, and disclosed in it: the catalogue's sample lines and
issue #1619's decodes of them (f78r.1, f91r.2-3), and the maintainer's decode of f75v.1.
