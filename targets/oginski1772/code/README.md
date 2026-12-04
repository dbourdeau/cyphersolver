# code
- As run (absolute sandbox paths kept unchanged, for provenance): dec.py (key_v1/v2 era; at filing it points at key_v2), dec3.py, dec_tx3.py, controlJ.py, controlJ3.py, runJ_s160.py, runJ2.py, runJ3.py, score3.py, controls_test1_chartrigram.py.
- portable/: the TEST3 decoder and control with paths made relative to this folder; logic unchanged (only path lines differ). Re-run at filing: `python3 -I code/portable/runJ3.py transcription/TX_t3_1_s165R.txt` gave the same figures as results/test3/CONTROLS_J.txt (J 0.3110; ranks 1, 1, 1, 1).
- The corpus is not included: fetch https://wolnelektury.pl/media/book/txt/przestrogi-dla-polski.txt to corpus/przestrogi.txt (md5 1dbdae862d942785a21de0255901dbb7; the runner asserts it).
- Key rules applied by the decoders: key/key_v1_RULES.md. Rule 4 (strokes cut letters at the start) is coded but strokes ('^') were not applied in the transcriptions: listed as a known gap.
