# ff. 263r-263v re-read against the 1824 print (24 Dec 2026)

Result: **129 of 159 cipher words** (263r 67/77, 263v 62/82). With ff. 264r-264v (632/663): **761 of 822, 0.926**. Class stays read in part.

Order of work: the two inherited transcriptions were aligned with no. XLIX (the print is external plaintext, so this is not a held-out test); protocol hashed before any image of this pass was opened (`PROTOCOLE.md`); disputed places looked at on the R8010 images; 21 changed or doubtful signs put, among 158 control signs, to a fresh AI reader who saw single signs and anonymous shape charts and no key, word or print; word list, answer sheet and scoring script hashed before that reading. The charts and the control crops are those of the tests on ff. 264r-264v. Key: `print_reread/key_print.json`, no value changed or added.

`python3 -I depouille.py`: controls 156/158; 18 of 21 tested signs won (one illegible, two read as expected on a chart below the 0.95 bar). It prints 133/159. `reading_263.tsv` is the figure of record: four further words are withdrawn (apuye, necessaire, qui, estant), each resting on a label or written doubt that was never put to the reader.

Limits: AI reader, not a person; no `sign_check` or `reading_review` is claimed. The words counted on the inherited transcription (R in `MOTS.tsv`) were listed by the agent that knew the key and the print, checked only by `corrige_transcription.py` against the decode; no hostile second review. One correction (viles) replaces two inherited labels by the one sign the image shows. The word division (159 words) is this list's and differs from the 169 of the earlier estimate. Hashes are local, with no outside timestamp. The crops and charts are cut from DECODE images and are not published.
