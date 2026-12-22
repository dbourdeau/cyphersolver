# Independent check of 20 December 2026: files

- `irish_T3.txt`: the blind transcription, by shape only, by an AI reader of ours (Claude Opus 5.5). Blocks C1 and C2 are the two messages of this target; blocks A and B are nenagh1921 and aerial1921, read in the same session.
- `FREEZE_blind2.sha256`: the hashes taken before the comparison, unchanged. Its other two files belong to the Musty diary review; one of them, a sheet of image crops, is not filed.
- `irish_replay.py`: rebuilds the keys from their keywords, compares the transcriptions and decrypts the blind one. Only the folder paths were changed.
- `replay_independent.txt`: its output on 20 December 2026.

To repeat, in this folder:

```
sha256sum --ignore-missing -c FREEZE_blind2.sha256
python3 irish_replay.py | diff - replay_independent.txt
```

The script counts yo[ug]et as one word, so it reports 15 of 18 and 8 of 9; `NOTES.md` counts "you get" as two (8 of 10).
