# delcarretto1576: blind second reading of c. 10r, L01-L11 (22 Dec 2026)

Two blind readers (sub-agents, Claude Opus 5.6) each read the whole cipher text from the images with a legend of sign shapes only: no key, no values, no published transcription, no list of doubtful places. The rule (`RULE.md`, in French, SHA-256 `6ca1201f3d31c581a834740dec57ddb102be6df0f9f36d19604a9f16c19f1371`) was written and hashed before any reader was started; the hash was not published beforehand, so the timing is by our record.

- A sign of the published transcription is changed only where both readers give the same other shape. Where they agree with it, or disagree with each other, it stays.
- The published key is applied unchanged. A hole becomes a sure word only if the key, on the corrected signs, gives exactly the letters of the published reading. No word is promoted by its sense.
- The rule is symmetric: a sure word whose letters no longer come out becomes a hole.
- One application, no third reader.

Limits: both readers are the same model, so their errors may be correlated. No person has checked these signs.

## Result

| | before | after |
|---|---|---|
| certain words of 182 | 149 (81.9%) | **165 (90.7%)** |
| probable / restored / unresolved | 25 / 2 / 6 | 10 / 1 / 6 |

19 holes became certain; 3 certain words became holes (Espinula, soa, maniere: the corrected signs give Spinula, sua, maniera). `changes.tsv` lists every changed token. Still under 95%: read in part.

Control (signs of the words that were already certain): each reader agrees with the published transcription on 580 of 608 signs (95.4%; bar 95%, so only just met). Most of the 28 differences are ρ against p, two signs with the same value (l).

**One choice made after seeing the readings.** Both readers noted on their own that the o-ρ figure is always one ring-bar-stem-ring sign, and that what differs is an open or a filled right ring. They write `oP` (open) and `oP.` (filled). Our `oPo` and `oP` both have the value o, so they were compared as one class; `oP.` / `oPo.` (u) stays apart. Counted as different signs, the control would fall under 95%. The choice cannot change a letter.

One agent had seen one image tile and the published reading before the rule was frozen; the readers had not.

## Relation to issue #2421

minimumnz (with Gemini 4 Neon) stated on 14 Dec 2026 that nine probable words read key-correct on the ink. This reading, made without that list, confirms eight of them (meglio, far, apporti, difficulta, debito, per, procura, havranno). On the ninth, *nostro*, our two readers disagree, so it stays probable.

Images: Estense, no licence stated, studied privately, not reproduced.
