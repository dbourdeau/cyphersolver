# Key fitted on squares 1-3, tested on squares 4-6

Scripts, frozen key and numeric results behind the comment of 9 December 2026 in issue #1402, filed at Daniel Bourdeau's request.
Credit for the song, the transcription (v3.4) and the layout: Anton Zaytsev.

```sh
python3 heldout.py fetch      # downloads the transcription, the published song and a control song into _data/ (not committed)
python3 heldout.py train      # fits the key on squares 1-3 and writes frozen_key.json
shasum -a 256 -c frozen_key.sha256
python3 heldout.py score      # fixed positions, squares 4-6, with controls: heldout_scores.json
python3 alignment.py          # same key, text allowed to shift: alignment_scores.json (about 25 s; needs a C++17 compiler)
```

Python 3 and NumPy. A fresh run on 10 December 2026 gave the same key and the same numbers. The one difference was `source_html_sha256`,
the hash of the control song's web page, which had changed around the text.

| Square | Fixed positions | Best local alignment |
|---|---|---|
| 4 | 66 of 169 | 157 of 169 |
| 5 | 17 of 169 | 163 of 169 |
| 6 | 11 of 143; 5 with the filed gap | 121 of 164, with the filed gap only |

Limits: this is a retrospective test. The route family, the division into squares and the earlier results were known. `PREREG.md` was
written before the fit, but it has no outside timestamp. The position of the gap in square 6 was inferred with the song in view.
These files do not contain the lyrics or the decoded text; keep `_data/` out of the repository, because the song is in copyright.

Youngwoo Yoon's word count in issue #1402 (10 December 2026) is separate work: 122 of 170 published words fully supported.

AI disclosure: written and run by OpenAI Codex and Anthropic Claude under the direction of Craig Vander Galien (@CraigVG). Code MIT,
text and data CC BY 4.0.
