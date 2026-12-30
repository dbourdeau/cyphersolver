# One key value for the letter of 29 June 1674: ~17 = je

30 December 2026. Made by one Claude agent for Brice Dudout, from the files of this folder; no image was opened and no person has
checked it. The key, the transcriptions and the readings are Andrew Beling's, with AI agents. Nothing outside this subfolder is changed.

**No clear of the time.** The five letters under 95% (9 May, 29 June, April f. 337, September f. 247, 29 April) have none, as NOTES
says. So the rule of #4889 (a clear copy of the same message) closes no hole here. We only looked for signs whose value a translated
letter of the same key settles.

**One found.** On 29 June, 192R l16, the word after "reciua y" is `gP ~39 ~17`, *a lo* and ~17. Key v6 has ~17 = *se*, so the word was
a hole ("aloje", supplied). In the first letter of 2 April the same three groups stand before 58 (*n*), and its clear copy has
"para que la **alojen** y den forrage". There ~17 is *je*. The *se* comes from one place in the letter of 7 September, where the only
reader marked the sign as doubtful and the other copy has 17 without a bar. See `key_value.tsv`.

| Letter | Key v6 | With ~17 = je | 95% needs |
|---|---|---|---|
| 9 May | 237 of 252 (0.940) | 237 (0.940) | 240 |
| 29 June | 43 of 46 (0.935) | **44 of 46 (0.957)** | 44 |
| April, f. 337 | 125 of 146 (0.856) | 125 (0.856) | 139 |
| September, f. 247 | 277 of 304 (0.911) | 277 (0.911) | 289 |
| 29 April, end | 37 of 42 (0.881) | 37 (0.881) | 40 |
| Six letters (with May f. 332r, 32 of 32) | 751 of 822 (0.914) | 752 (0.915) | |

`python3 -I dudout/count-3012/count.py`, from the target folder.

**Limits**
- 29 June passes with no word to spare, and the value rests on one place in one translated letter.
- The rule and the list of holes were hashed before the search over all the holes, but after ~17 had been seen (`RULE.txt` says so).
- As a control, for 20 codes with a known value we drew one aligned place each at random (seed 3012): 14 of 20 gave the value of key v6.
  A single place is therefore weak in general. Here the groups on both sides are fixed by the clear and spell a whole word.
- The image of 290R l25 would decide: if the bar is really there, ~17 also stands for *se* and the word should stay a hole.
- The two holes left on 29 June are 42 for "el" (*ce* in key v6; the sign has no bar) and 56 (*l*) alone before "Ypre".

**Images to look at** (BNE Digital, `https://bnedigital.bne.es/bd/es/viewer?id=c8c4fef0-4231-43f0-9270-c8a6f84a4215&page=N`): N = 307, right
page, l22; N = 290, right page, l25; N = 289, left page, l4; N = 192, right page, l16.

**A lead, not counted.** ~z is *os* in "desinios" (289L l16, 291L l11) and "vazios" (302R l10), but *is* or *ys* in "pais" (199R l11,
266R l24) and "Artoys" (267L l8). In "vazios" the two blind readers of 26 December wrote `z|~z` and `#Z`; on 251R l17 both wrote `~z`.
There may be two signs. If the one on 251R l17 is *ys*, `17 ~z` gives "seys", the word supplied there (September would have 278 of 304).

Files: `RULE.txt`, `holes.tsv` (the 71 holes before), `rule_and_holes.hash.txt` (their SHA-256), `key_value.tsv`, `count.py`.
