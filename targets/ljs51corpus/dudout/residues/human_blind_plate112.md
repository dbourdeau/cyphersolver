# LJS 51 residues: blind shape check by a human (plate 112, 29/11/2026)

Third reader: Brice Dudout, blind. He saw only shape vignettes (one framed sign per question, numbered shape options, no letter names, no plaintext, no alignment). He did not know which option reader A or reader B had chosen.

**Set-up.** 13 questions: 10 targets, one for each plate of the 28/11 reading (two for the 33r.4 cups), and 3 hidden controls with a known answer. The selection rule and the expected answers were hashed before the vignettes were made (sha256 `45c050ad723f203c6cccc90fecb57b0e43e85b83234f744e6622804b002b4577`). An amendment fixed two crops only, with no change to targets, options or controls (`990be8d18de13886711a5df65c98f67c70c10947ece2f1fa6b56f338ef48787d`). Answers file sha256 `b166ba5c40938463ce0ba4d1091e2239edae3bdb01d95031a20d586416dcdbfa`. Question and option places come from fixed seeds; the key is kept off the repository. The images are Penn LJS 51 (OPenn, PDM 1.0).

**Controls: 3/3 correct** (101r chevron, 33r comb, 24v ع).

**Rule.** A change counts when 2 of the 3 readers agree and at least one of them is blind (reader B or Brice).

| | place | reader A / reader B | Brice (blind) | effect |
|---|---|---|---|---|
| R1 | 24v.6 l.9, lam-alif | hooked bar / hooked bar | hooked bar | confirmed: three lam-alif forms |
| R2 | 24v.6 l.10, البلاغه | not F / G or other | other ("an S with a wave on top") | not the Sr sign, 3 votes: kept out of Sr. Value غ stays {probable} |
| R3 | 33r.4 l.9, فجي | toothed cup / undecided | toothed cup (hesitant) | **restored, with a reserve**: S12 -> S11 (ي) |
| R4 | 33r.4 l.10, end of الحاجري | toothed cup / undecided | toothed cup (hesitant) | **restored, with a reserve**: S12 -> S11 (ي), ر not written |
| R5 | 33r.4 l.10, hourglass | hourglass / hourglass | hourglass | confirmed (ل of الحاجري) |
| R6 | 33r.4 l.7, كنت | وافيت triangle / same | same | confirmed (ت) |
| R7 | 101r.2 l.7 | seated loop / same | same | confirmed (ه and ح are two forms) |
| R8 | 103v.2 l.6, 3rd scraped sign | illegible / I probable | I ("with extra legs") | Daniel's reading kept (2 votes for I) |
| R9 | 81r.5 l.8, table | same table / same | same | confirmed: no split, the ف/ق break stays open |
| R10 | 59r.2 l.5, ▱ | other / other | other ("like the long triangle, but not a triangle") | ▱ stays a separate sign; ▱ = ن is not supported |

For R3 and R4, Brice chose the toothed cup but wrote that it was between the two forms; reader B was undecided too. The split is counted under the 2-of-3 rule, but it is the weakest change in the set.

## Count with the third reader (`results.txt`)

| chain | after #1056 (A and B) | after plate 112 (2 of 3) |
|---|---|---|
| 33r.4 | 80/82 = 97.6% | 82/82 = 100% |
| other 7 chains | unchanged | unchanged |
| **Total** | 471/477 = 98.7% | **473/477 = 99.2%** |

Four breaks remain: in 24v.6, و in قمر and ا for ن in نسل; in 81r.5, the table (ف/ق); in 103v.2, the third "I" (ه/ا).

## Status of the ten targets

- Sure, 3 readers: R1, R5, R6, R7. R9 and R10 are also sure, but they confirm that nothing changes.
- Sure as a shape, value {probable}: R2 (غ).
- Counted with a reserve, {probable}: R3, R4 (ي). In الحاجري the ر is [restored] (not written).
- Daniel kept: R8.
- Still ‹unresolved›: the ▱ of 59r.2 (R10) and the 81r.5 table (R9).
