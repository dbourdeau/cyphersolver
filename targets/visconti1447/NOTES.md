# Filippo Maria Visconti to Francesco Sforza, Cusago 23 Jan 1447, in the Duke's second key (BnF italien 1584 f. 15)

Status: read (deciphered with DECODE key R5324; checked against the clear text f. 16 on the same mount).

## The document

BnF italien 1584 (Archivio Sforzesco, 1447) f. 15: a parchment slip wholly in cipher, 15 lines, Duke Filippo Maria
Visconti to his son-in-law Count Francesco Sforza, dated in cipher "Cusaghi die vigesimo tertio ianuarii" (Mazzatinti,
*Inventario*, 1883/1887: "Lettera del Duca al medesimo (Cusago 23 gennaio). In cifre: membran."). Gallica ark
`btv1b100373864`, canvas 17 (upper piece); IIIF image API `openapi.bnf.fr/iiif/image/v3/ark:/12148/btv1b100373864/f17/`.
Below it on the same mount is f. 16, the same letter in clear ("Filia 1447. 13 Januarii. Cusaghi" in a later pencil;
dated in the text "Cusaghi die vigesimo tertio Januarii"), not listed separately by Mazzatinti.

Split out of `targets/visconti1446/` on 29 Oct 2026 (one key, one entry): the Duke's twenty other slips of Nov 1446 -
Mar 1447 are all in his other key, R5323, and are written up there.

## Key

`key.md`. ASMi Carteggio Sforzesco cart. 1597 no. 24 = DECODE **R5324**, an 18th-c. copy headed "Filippo Maria Duca di
Milano", catalogued on DECODE as a key with no names and a 1450-1555 date range. Found 28 Oct 2026 while fetching the
15th-c. keys of cart. 1597 (R5301-R5340) for the visconti1446 slips: nos. 23 and 24 carry the Duke's name. R5323 fits
those slips; f. 15 opened with signs R5323 does not have, and R5324 fitted it from the first word ("Per vostre
lettere date ...").

## Reading

`texts/f15.md` (per line: signs, values, plaintext; comparison table), `texts/f15_reading.md`, `texts/f15_en.md`,
`texts/f15_tokens.tsv`, `texts/f15_signs.txt`, `texts/f15_clear.md` (f. 16 transcribed).

722 cipher tokens (87 distinct; `docs/_check_profile.py --measure texts/f15_signs.txt`): 686 read, 22 nulls, 14 unread
= 95.0% of all tokens, 98.0% of the 700 non-null tokens. Against f. 16, over the 629 tokens that carry text up to the
date: 604 agree = 96.0%; the 23 disagreements are wording and spelling (cipher "recordi" where f. 16 has "pareri",
"mandaremo"/"mandamo", "Pedro da"/"Piero de", "conseglii"/"consigli"). So f. 16 is a parallel clear minute, not a copy
made from the cipher.

The Duke thanks Sforza for his letters of the 11th and his advice, which shows he is worthy of his forebears, and
following it will send another ambassador to the Pope and the King of Aragon, besides Pietro da Pusterla and Antonio da
Trezzo, to act for "the Count" and take orders from him and from Sforza. The slip ends, after the date, with the Duke's
full title in cipher: "Filippus Maria Anglus, Dux Mediolani etcetera, Papie Anglerieque comes ac Ianue dominus".

## Prior solution

f. 16, the clear text, has sat on the same mount since the letters were filed: the letter was never unread. What is new
here is the key's identification (R5324 is unlabelled on DECODE) and its check against a clear text. The clear text was
in view during the transcription (worker A calibrated the slip's sign shapes on it).

## Second look at the scan (issue 2357, 15 Dec 2026)

Craig Vander Galien (with Gemini and OpenAI Codex as tools, all model work internal; he reports having reviewed the check himself, so it is an AI-assisted check, not counted as a second human reader) compared selected groups on L1-L6 of the 15-line slip on f. 15 (canvas 17, native 7746 x 5332; 296 positions across those lines in `texts/f15_tokens.tsv`) with the published account of R5324 (`key.md`). L7-L15 and the clear copy on f. 16 were outside his check. He took the published positions for comparison and accepts the published readings; his own first pass split some compounds, joined others and recorded fine strokes separately. **Not applied; the two sign proposals were looked at here only for L5.2.**

- **L5.2 (x 4280, y 1210).** A dark mass with a distinct upright on the left and a filled bowl on the right, as in an inked-in b; the table has `●` with `e[?]`. He favours `b = e`, in the continuation of *vedere*. **A crop of the line (checked here)** shows a filled bowl with an upright on its left, which fits his description; the letter is e either way, so only the sign label would change. Not changed in the token file.
- **L5.41 (x 6560, y 1250).** `ʒ` where the table has `ꝑ` with `o[?]`, the two curves resembling L2.17 and L4.18; the o row of the key gives `ʒ`; this supports *cossi*. Not checked here.
- **L5.4-5 (x 4470, y 1220).** He first wrote `ol` together and now sees a loop with a short stroke to the left and a distinct L; he cannot separate `6` from `ꝺ` here and keeps `n[?]` (the published comparison with f. 16 already notes *ne* against *no*).
- **L2 after 34 (x 5990, y 1030) and after 49 (x 6840, y 1060).** A fine vertical stroke touches the arm of `4` between *fideli* and *favorevoli*, and another comes before *record-*; similar strokes occur on L3-L5, absent from the sign lists, perhaps dividers. He would not count them as tokens, and asks for a note on how the transcription treats them: the token file counts none (the 722 tokens are unchanged).
- First-pass differences he accepts for comparison: `am` for `cim` at L1.1 and `ceb` for `cab` at L1.38 (the key notes derive `cab` from the clear copy); the second v of *favorevoli* is supplied; the dots and crossed stems before *areri* on L6 stay uncertain.

## Remaining gaps

- five signs between the date and the title, and seven after the title - blocker: too-short; isolated groups with no
  context (the closing groups of the R5323 slips are padding, `targets/visconti1446/texts/closing_groups.md`)
- two signs in the text (l. 8 first sign, l. 9 last sign) - blocker: illegible; at the slip's edge

## Escalation

- [x] siblings: the twenty R5323 slips of the same correspondence (targets/visconti1446); none is in this key
- [x] clear-pages: f. 16 on the same mount is the clear text, transcribed and compared
- [x] known-keys: R5323 and R5324 tried; R5324 fits
- [x] print: Mazzatinti 1883/1887 lists the slip only; no edition found (web search 29 Oct 2026)
- [n/a] key-rebuild: the key is on DECODE; three code words not on the copy were read against f. 16
- [n/a] retry: the open signs are padding-position groups and two edge signs

## Log

- 28 Oct 2026 (Opus 5.5, with subagent worker A): canvas mapped; R5324 identified; f. 15 transcribed and deciphered,
  compared with f. 16.
- 29 Oct 2026: split into its own folder from targets/visconti1446.
