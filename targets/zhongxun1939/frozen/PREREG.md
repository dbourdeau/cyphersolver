# zhongxun1939: frozen plan for the replay (14 Dec 2026, before the real-key run)

Files frozen below: `transcription.txt` (keys, rules and exercises as on the images) and `decode.py`.
`decode.py --pre` was run first (`verification/pre_freeze_2026-12-14.txt`):
- Plants: 1,200 of 1,200 round trips, with random plaintexts, keys and tables in all four methods.
- Controls: 1,000 random keys (a 5-digit 底碼, a 4-digit 暗碼, five random substitution rows). The best control scores
  0 characters on EX 1B and 2B, 0 groups on 1C and 1 group on 4A.

Test, one run:
- EX 1B and EX 2B (the printed received telegrams): pass if each decrypts to all 6 characters of 信仰三民主義. The bound
  is fixed now: a control may score at most 1 of 6 on either (best seen before the freeze: 0).
- EX 1C and EX 4A (a student's pencil answers): the replay's encipherment is compared group by group with what the
  student wrote. These are reported as counts, not as pass or fail, because the student can be wrong. Bound for
  controls: at most 1 group.

A miss is reported as a miss. The transcription is not edited after this freeze.

f3093fa74c3cd7d3acda786cb77aa6b78fd59c2f30e4ed7b44d6b917987edbc7  transcription.txt
b90400b70c3d3df4909174ea820b70e089c8cf5a7bdbe6c64657c7226f024074  decode.py

