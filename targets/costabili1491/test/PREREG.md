# Protocol, written 2026-12-23 12:34 CET, before any transcription or computation

Known at this time: the 14 or so sign values noted on 27 Oct 2026 (costabili-1491, from the glosses of 1491 nos. 7 and 16);
the writer of this protocol has SEEN the clear slip of 1491 no. 37 (Vestigia 2998) and the three cipher runs of 1488 no. 10
(Vestigia 2745), and has decoded nothing from either.

1. Training: Vestigia 3005 (22 Dec 1491), recto, against its period clear copy Vestigia 4065. The key is frozen (SHA-256)
   before the held-out cipher is decoded.
2. Held out: Vestigia 2998 (1 Nov 1491), every cipher run visible on the page. Signs copied by a second reader who sees neither the
   clear slip, nor the key, nor any reading. Copy frozen before decoding.
3. Reference: the period clear slip of 2998, transcribed from the image; abbreviations expanded in a separate file.
4. One measurement: character agreement = 2*M/(len(decoded)+len(reference)) (difflib, letters only, u=v, i=j=y, doubled letters
   single, h dropped), code signs without a letter value left out of the decoded text.
   Controls: 200 keys with the values shuffled among the signs. PASS if agreement >= 0.85 and >= best control + 0.30.
5. 1488 letter: the frozen key is applied once to the 23 or so signs. No reading is claimed unless every run gives an Italian word or phrase that
   fits the sentence. If it does not, the letter is reported as in another cipher and not read; any later proposal is
   labelled hypothesis.
