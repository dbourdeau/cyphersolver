# Count with the interlinear decipherment, 30 December 2026

A word written over the cipher at the time counts as read (Daniel Bourdeau, issue #4889, 29 December 2026). A contemporary decipherment runs between the cipher lines of c. 50r. The signs, the key,
the reading and the first copy of that decipherment (`gloss_c50r_firstread.txt`) are the work of lccompany (WAINUT). We recounted, and had the decipherment copied a second time from photographs of the page.

| | Words | Share |
|---|---|---|
| cipher words | 197 | |
| key alone (`python scripts/check_marks.py 50`) | 181 | 91.9 % |
| **key or gloss, after the second copy** | **189** | **95.9 %** |
| key or gloss, from the first copy only (superseded) | 189 | 95.9 % |
| bar (95 %) | 188 | |

## The second copy

- **Reader.** A new AI agent, shown only photographs of the page. It was not told of the open words, the key, the reading or the first copy. Its copy is [gloss_second_copy.txt](gloss_second_copy.txt),
  exactly as it wrote it; `{sign: che}` is what it took a looped sign to stand for.
- **Rule.** [RULE-2.txt](RULE-2.txt), SHA-256 `480c6c0759a7321b30c8e8d3b7baee007e88d02577c97f8cf57260999820736e`, written before the reader started; the hash was kept locally and not published.
  Who wrote it had seen the photographs and the first copy.
- **Valid.** The rule asked for 145 of the 181 words given by the key alone. 156 stand in the new copy but for spelling (`python align2.py words.tsv gloss_second_copy.txt`). In the first copy it was 149.
- **Decisions.** [holes-2.tsv](holes-2.tsv). Counted (8): *hauer, fatta, attenderui, si, possono, dare, haura, rispetti*. Open (8): *saria, piu, se, le, dirmi, la, in, dependente*. (*saria* was counted at first; the reader wrote `sa[e?]ria`, a mark of doubt, so by points 1 and 5 of the rule it stays open.)
  Against the first count, *fatta, possono* and *dare* come in, and *piu* and *dirmi* go out.
- **Margin.** One word. The weakest is *dare* (a raised *a*, which the notes of this folder call "not plain"). Without it the count is 188, just on the bar.
  *si* and *possono* are neighbours, and each was open.

The photographs were taken on screen by Brice Dudout from the library's own viewer (Biblioteca Estense, Este (d'), Ercole II d'Este, sfasc. II, cc. 50-51). They are not in this folder.

## The first count

Made from the files, without the image: [RULE.txt](RULE.txt) (SHA-256 `507ca1f3239ef06e4504061376fd7b4d172c06e5a52f5122afbea28940d82173`), [holes.tsv](holes.tsv), [words.tsv](words.tsv). It was not blind.
Its control: of 20 words read by the key and drawn at random, 18 have the same word in the first copy; the others are *andati* (*andar*) and *questa* (*quella*). The second copy has *andati* and *questa*, as the signs do.
The key was built from the gloss of rows 1-9, so these comparisons test the copies and the alignment, not the key.

No word or mark of the reading was changed. No person has checked this.
