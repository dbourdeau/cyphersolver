# nyconsulate1891: key No. 375, Russian consulate in New York, 1891-1895 (catalogue 756)

NARA, RG 64, *Records of Imperial Russian Consulates in the United States, 1862-1922*, microfilm M1486,
roll 83, target 2, New York consulate, box 124, file unit
[571170362](https://catalog.archives.gov/id/571170362). The images are public domain, but none is
committed here: text, frame numbers and SHA-256 only.

## Who did what, in order

**Andrei Aleksandrov came first in public.** On 19 Nov 2026 he opened issue #803 with the first posted
table of key No. 375. It has 472 values: 240 in rank 1 and 232 in rank 2, of which 285 are directly
attested and 187 source-aligned. With it he posted digit transcriptions and decodes of six letters (3902,
4945, 5078, 5015, 519 and 4166). He found that frame 0745 holds the clear of 4166, and he tied the key
number to 4945 through the "шифр 375" written on frame 0732. He then filed PR #840. It added
`key375.tsv`, a frozen 471-value checkpoint with a preregistration, the six digit files with the NARA
frame hashes, the unedited decodes, `contemporary_texts.md`, `translation.md`, a standalone
`reproduce.py` (including a 9,999-permutation holdout check on 4166: 15/15) and a profile. His work was
AI-assisted, with OpenAI GPT-6.2 Astra and Google Gemini. The maintainer reproduced his counts (#803,
#840). #840 was closed unmerged on 1 Dec 2026 under the 4-day rule, with points still open (listed in
the closing comment). Nothing in it was rejected.

**His files are not copied here.** They are his work, and he can still push to his branch and reopen
#840. When that happens, his files go in this folder beside ours, and his profile can replace this one.

**Brice Dudout's files (`dudout/`)** are an independent table, K2, built by Claude Opus 5.5 agents from
six cipher/clear pairs. It was frozen on 28 Oct 2026, but that date is only our claim: it rests on local
files and there is no public record. Priority therefore stays open, as the maintainer decided in #803. We
had not seen Andrei Aleksandrov's table before 19 Nov. What these files add:

- **The seventh letter, 5012** (7 Mar 1895, frames 0834-0836), with its contemporary worksheet on frame
  0837. It is not in the #803 set.
- **Five frame readings that correct the #803/#840 table.** The maintainer checked them on the frames
  (#803, #840, 21 Nov 2026):
  - I/787 = яв, not I/387: 757 L05 g16 is 78;
  - I/528 = рт: frame 753, line 6, reads «предлагается»;
  - I/167 = ео, not I/163: 770 L05 g2 is 74;
  - II/399 = ат, not II/394: 770 L08 g18 is 99;
  - II/648: 752 L09 g1 is 16.
- **One correction in Andrei Aleksandrov's favour:** II/245 = ас. It is in the errata, and the frozen
  file is unchanged.
- **A cross-check.** Of the 468 codes both tables fill, 464 agree (99.1%: 282/283 K, 182/185 A). Both
  tables come from the same clear copies, so this checks transcription and alignment. It is not
  independent evidence.

## Files in `dudout/`

| file | what it is |
|---|---|
| `table375_K2.json` | Frozen table, byte for byte, SHA-256 `bbce508f81c3a5423ba580d344c280b6ecc11b27dd121f2a2469f1f55be92e04`. Keys are `code|rank`. 680 cells, 7 of them with two values. |
| `K2-errata-2026-11-19.tsv` | Errata after the frame checks of #803, in French, one row per code (frame, line, group, reason). |
| `working/c*.txt`, `working/p*.txt` | Digits of the seven letters; clear of the six pairs in 24-column transparent lines (`?` = letter left out of the table). |
| `frames.tsv` | NARA frames used: SHA-256 of each TIFF as downloaded, URL, download time (28 Oct 2026, UTC). |
| `scripts/build_K2.py` | Rebuilds `table375_K2.json` byte for byte from the six pairs. |
| `scripts/loo.py` (+ `align.py`, `check.py`, `decode.py`, `pairs.txt`), `loo_out.txt` | Leave-one-out: 1,323 sure bigrams, 856 decided (65%), 851 correct (99.4%). Labels in French: *sûrs* = sure, *couverts* = decided, *justes* = correct. |
| `scripts/cmp_issue803.py`, `scripts/cmp_issue803_out.txt` | Comparison with the 472 values as posted in the body of #803 (464/468 and the 4 + 4 lists). Once `key375.tsv` is in the repository, it should read that file. |
| `SHA256SUMS.txt` | Hashes of the files above. |

```
cd dudout
python3 scripts/build_K2.py | cmp - table375_K2.json
python3 scripts/loo.py
gh issue view 803 -R dbourdeau/cyphersolver --json body -q .body > issue803.txt
python3 scripts/cmp_issue803.py issue803.txt table375_K2.json
```

## Status

The result is "decoded, not read", with a partial key recovered from adjacent plaintext, as the
maintainer classed it in #803. 4945, the only letter without a clear, has 3 of 18 words sure with K2.
Whether the paired letters also count as read from the texts of the time is for the maintainer to
decide.

Open: #840 (Andrei Aleksandrov's files); `compare_375.tsv`, from a script both contributors agree on;
II/487 (яр in 519 by sense, ыс on the 5012 worksheet); Brice Dudout's «23» on 770_L07 (not supported)
and «17» on 755_L01 (not checked yet); the later circulars of catalogue 756 on the roll (1906, 1910 and
after).
