Status: read in part (Brice Dudout, with Claude, 3 Dec 2026). R1137 P2: 86 of 162 cipher words sure (53.1 %, the
README rule; 87 before the maintainer review of 3 Dec 2026 moved circa to probable), 145 sure + probable (89.5 %); the key beyond the step-of-five spine is not validated on unseen text.

# Cistarelli 1520: a fuller reading on Orakwue's step-of-five key (Brice Dudout, with Claude)

A contribution to the target `cistarelli1520`. Nothing already in the target is changed except `profile.json` (steps,
credit and texts added; class and documents' state, see below) and a short section appended to `NOTES.md`. No image,
crop or derivative of any image (DECODE, Vestigia, ASMo) is included: only text.

## Credits

- **Chimdindu Denalex Orakwue** (issue #843, PR #847) published first the alphabetical step of five, with 50 unused
  and 96 = u/v. This reading stands on his spine. We had reached the same progression on 28 Oct 2026 but had not
  published it.
- **Independent reading by Fable (Anthropic API)**, model `claude-fable-5-2`, run on 11 Nov 2026 from our
  transcription only, without any image. Fable proposed the values beyond the spine, the digit emendations listed
  below and most of the word division. Its values were reached without seeing Orakwue's table (filed later).
- Brice Dudout: blind shape check of 9 of Fable's digit emendations on the image (11 Nov 2026; 9/9 confirmed, both
  control questions answered correctly), and the V1908 line 7 / 27 arbitration below. Claude Opus 5.5 assembled the
  files and the count.

## Key (`key.tsv`)

Spine (Orakwue): 10 b, 15 c, 20 d, 25 e, 30 f, 35 g, 40 h, 45 i, 55 l, 60 m, 65 n, 70 o, 75 p, 80 q, 85 r, 90 s, 95 t,
96 u; with 0 = e, 86 = a, k = a, z = o, f = t.

| sign | this reading | Orakwue (`../../orakwue-step5/key.tsv`) |
|---|---|---|
| y | n | n (agree) |
| x | m | m (agree) |
| h | r | r (agree) |
| u | l | l (agree) |
| 84 | e (the conjunction) | r |
| isolated 5 | i | a (the spine value) |
| gl | p | no value |
| 97 | s, with "9 70" regrouped as "97 0" in L14, L15, L18 (no digit changed) | no value |
| 99 | z (in zo, mezo) | no value |
| n | d | no value |
| m | c (circa, che) | no value |
| c | u (uoleuo; V1908 l. 7 quello) | no value |

The two disagreements, stated as they stand. **84**: e makes a word in all seven places (e.g. L15 "{e} cun {fatica}
{e} a la {fierra}", L18 "{ondese} {e} {mezo}"); Orakwue's r is the spine-style reading. **Isolated 5**: in the eleven
places it occurs (milia, mile, tolti, antonio, assai, meglio...) i fits; a = 5 of the spine is never needed, since a
is written 86 or k. Neither point is settled by an outside text; an image of V1908 lines 28-32 or another letter in
this cipher would test both.

## Digit emendations by Fable, accepted as probable (not checked on the image)

L02 55->65 (canbio), L04 10?->85 (per), L06 85->86 (milia), L06 90->80 (questa), L12 10->70 (preccio), L15 25->15
(fatica), L15 9?->5 (fierra), L19 95->96 (uenuta), L24 95->90 (si). Each falls into a confusion noted in the
2 Oct 2026 spot-check of L04-L07 (8/9, 4/9, 0/5/6, 80/86) or concerns a group already marked doubtful. They are
flagged `f` in `T5.txt` and every word they touch is counted probable.

**Set aside:**
- L12 "int#ade" stays restored: it would need both 95->45 and a value 6 = r attested once.
- L01-L02 "[lett]ere" stays restored: the edge is torn, the letters are not in the cipher.
- Fable's other conjectures (L04 "pinci per ducato", L05 "in mane", L06 "far" with 5 = a, and readings in L02, L03,
  L08, L10) are not used; the words stay unresolved.

## V1908 lines 7 and 27: proposed transcription

Four readings were compared: `../../v1908_transcription.txt` (from the photo of a photocopy), our 28 Oct 2026 reading
of the Vestigia image, and two blind passes on a new ASMo photograph of the original (personal use only; not shared).
The majority reading at each position:

```
V L07: 80 c 0 55 u 70 60 25 35 u 5 z 85 86 x 0 y f 70 m 40 25 gl z 95 45 75 70 h f 86 85 0
V L27: 60 86 y 20 70 gl 0 h
```

Against `v1908_transcription.txt`: line 7 "c 0" for "60?", "5 z" for "5? 2?", "40" for "90", "gl z" for "g k 2?";
line 27 "gl 0" for "80". The existing file was right on line 27 "20" and line 7 "85" (we had first read 70 and 55).
"portare" agrees with the joint anneal in NOTES.md.

## Count

| | sure | probable | restored | unresolved | sure (README rule) | sure + probable |
|---|---|---|---|---|---|---|
| R1137 P2, 162 cipher words | 86 | 59 | 2 | 15 | 53.1 % | 89.5 % |
| V1908 l. 7 and 27, 7 words | 0 | 7 | 0 | 0 | 0 % | 100 % |

circa (L16) uses m = c, a value proposed by Fable alone: it was counted sure in the contributed count (87) and is
probable since the maintainer review of 3 Dec 2026. FICHE-LECTURE-v2.md keeps the contributed count.

The 15 unresolved words (L02-L06, all of L08, L10, L19) depend on the digits, not on the key; only a better image of
R1137 P2 can settle them.

## Validation

None. The only unseen cipher in this system is V1908 lines 28-32. On the ASMo original they are too faded for a
reliable transcription: two blind passes agree on 0.742 of the groups and only 132 groups are legible, under our
150-group minimum. No measurement was made and those lines are untouched.

## Files

| file | what |
|---|---|
| `reading.md` | the reading as sentences, markup, count, English translation |
| `decryption.txt` | `key.tsv` applied to `T5.txt` sign by sign, unedited |
| `key.tsv` | the key used (spine + values above) |
| `T5.txt` | transcription of R1137 P2 cipher + V1908 l. 7 and 27 (comments in French; `f` = Fable emendation, `v` = blind shape check, `g` = regrouping) |
| `MOTS-v2.tsv` | every cipher word with its class (S sure, P probable, R restored, I unresolved) and reason (French) |
| `FICHE-LECTURE-v2.md` | the full worksheet (French) |
| `SHA256SUMS` | hashes |
