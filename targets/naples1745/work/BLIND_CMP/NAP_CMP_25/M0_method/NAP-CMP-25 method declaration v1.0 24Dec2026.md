# NAP-CMP-25 method declaration v1.0, 24 Dec 2026: BLIND_N5 (R8102) against our frozen first transcription (written and stamped BEFORE any comparison or decode)

Method: NAP-CMP-24 v1.1 with addendum v1.2 (out/NAP_CMP_24/M0_method), applied to one record. Scripts are copied from NAP-CMP-24 and changed only where named here.

1. Input: out/BLIND_N5/blind_figures_v1.0.txt, SHA-256 590b92fe07f857da1d3de8f65aec797320ae85098bcde99b705f4236ea468ec3; equals its stamp manifest 53e26323d1062e90ed493bfdde03808bd7fb887c3ada229ad6a08d5fc9faa25e (4 of 4 RFC 3161 verify). Record R8102 (one page, IMG_R8102_I36612_P). The reader wrote stage A before opening any package file.
2. Package: pkg/naples1745 checked first (sha256sum -c against stamp manifest ea3a6732...2536ede, 817 files; 4 RFC 3161 tokens) and the three key hashes against KEY_WITHHELD.md s.2. The decode and controls scripts assert the hashes again before loading a key.
3. Ours: the frozen S2_03b first transcription (raw/R8102.txt; tokenised S2_03b transcription v1.0), key A v1.0, decoder S2_03b/D1_decode/decode_v1.0.py; figure of record from the ledger (226/300 = 75.3%). Note: 22 units of R8102 (two lines) were a held-out fragment in S2_01; the rest is held out for key v1.0.
4. Parsing: N5 has the N4 layout ("Lnn ... [n=..]"); parsed as N4 (nap4 rules) through nap5.py; [a|b] = one figure, first option decoded; d[?] = d with doubt. L21 "1082" is kept as figures on both sides.
5. One alignment unit (one page each side). Agreement = (AGREE + AGREE_AB) / columns compared. Under 90.0% is flagged for a person.
6. Decode once with the frozen key, no emendation. In-key % and vocab-word % beside ours, first pass S of record beside them. Disagreement verdicts by rule (v1.1 s.5). 5,000 class-preserving key shuffles at seed 20261112 and at seed 7 on the blind decode.
7. Combined table: N1 + N2 + N3 + N4 (stamped NAP-CMP-23/24 outputs, not re-run) + N5, every record, then the new total. Target 56 of 56 records R8090 to R8145.
8. No image is opened in stage B. No key value or decoded text goes into RESULT. Nothing is sent.

AI-checked; no person has checked this by hand.
