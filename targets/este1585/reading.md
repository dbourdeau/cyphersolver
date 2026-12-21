# este1585 - reading of BnF, Cinq Cents de Colbert 338, p. 523 (whole page in cipher)

Read in part (5 Nov 2026; **updated 21 Dec 2026, PR #8b** after zoomed inspection of Gallica `btv1b10033937d/f275`, attestation of `y = [Espagne]` from Colbert 338 p. 513 margin and p. 515 clear copy, `A = [fait]` from `f. 272 v` L07 gloss, `oob = null` across 23/23 places, and visual correction of L4 t4 `M`, L4 t32 `y`, L15 t24 `venT`).

Counted by script on the word list below: **195 words: 165 certain, 16 probable, 2 restored, 12 unresolved**, so strict read share (certain words only, README bar) = **165/195 = 84.6%** (up from 146/200 = **73.0%**; certain + probable = 181/195 = **92.8%**). Under 95%: **read in part**.

What changed from 5 Nov 2026 (146/200 = 73.0%):
- **5 non-word null tokens removed** (4 standalone `{oplus}`/`{e}` from `oob = null` on L1 & L22, plus `{g}` at L4 start where zoomed scan shows large `M` = null; `oob` inside `peine` on L22 is also null).
- **4 unresolved code words resolved to certain**: `y` L1 (`[Espagne]`), `y` L4 end (`[Espagne]`, previously mis-transcribed `Z7` — visually identical `th o y M`), `A` L1 (`[fait]`, `K-C02` validated & attested by `f. 272 v` L07 gloss `fait`), `venT` L15 (`[faire]`, visually `venT` with square/hooked foot).
- **1 unresolved code word moved to restored**: `A` L11 (`[Florence]`, visually boxed `A` between `de` and `fut`; marked restored because `A` is `[fait]` elsewhere).
- **15 probable words promoted to certain** under the exact rules already used on pp. 517, 518, 513 and f. 271 (Tomokiyo code words already in `key.tsv` `value_measured`: `Xs` = `[le pape]` x3 words [`le`, `pape`, `pape`], `Z7` = `[qui]` x2, `BIGA` = `[pour]` x2; validated `K-C02` values `newt = nn` x3 [`donner`, `donna`, `vienne`], `aj = f` [`refusé`]; R14 blind-shape-sheet exact readings [`l'a`, `il`, `premier`, `nouvelles`]).

Conventions: the text is the decryption of `transcription.txt` (reading copy) with `key.tsv` (`value_reading`), cut into words, with the spelling of the cipher kept.
- a bare word is **certain** (every letter given by the key or an attested code word, clear sense);
- `*word` is **probable** (one letter/slip or non-literal code expansion);
- `[x]word` is **restored** (letters supplied by sense or single-token slip: `[m]ais`, `[Florence]`);
- `{xxx}` is **unresolved** (the decoded letters are shown).

## Word list (as counted)

{longmnna} {quiuigdage} que le Roy d' [Espagne] a [fait] *rechercher le pape {g} de donner tiltre de Roy *qu'il {adet} et que Sa *Saincteté a ce que le {a} dict l'a tout nettement l' refusé [m]ais que le {e} est adverti que {asin} refusé ledict Roy d'[Espagne] et adressé a l'empereur ou il poursuict fort {l} d'obtenir tel tiltre et sur ce que je disois {lace} {ls} qui m'en ont parlé que ledict sieur empereur ne {odouloict} *bailler icelui tiltre de son aucthorité sans y apeler de ses *electeurs lesquels y debvoient premier consentir a on m'a dict *que lorsque Cosme duc de [Florence] fut *créé grand duc *de Tuscane l'empereur seul lui donna tel tiltre de sa *plaine aucthorité sans en rien communiquer ausdict {m} *electeurs de quoi j'ai pensé *vous adviser afin de le [faire] entendre au Roy pour prandre la dessus tele resolution *qu'il lui plaira mais je *vous prie *qu'il ne se saiche de qui que ce soict que tel advis vienne de moi pour ce que je me *trouverois privé a l'advenir de sçavoir de teles nouvelles par la voie de *ceulx du pape lesquels encores je meterois en peine

## Note on the historical reading (`Roy d'[Espagne]`)

With `y = [Espagne]` attested by both the margin decipherment of Colbert 338 p. 513 (`en Espaigne`) and the contemporary clear copy on p. 515 (`d'Espaigne`, `en Espaigne`), line 1 and line 4 end both read **`le Roy d'[Espagne]`** (`th o y`). We report what the cipher literally reads without forcing an external diplomatic identity onto `y`. Whether the cipher clerk wrote `y` accurately for Philip II or substituted it for another prince is left open as a historical question beyond the cipher text.

## The text (normalised, spelling of the cipher kept)

… {name} que le Roy d'[Espagne] a [fait] rechercher le pape {…} de donner tiltre de Roy, qu'il {…} ; et que Sa Saincteté, a ce que le {…} a dict, tout nettement l'a refusé ; mais que le {…} est adverti que, {…} refusé, ledict Roy d'[Espagne] s'est adressé a l'empereur, ou il poursuict fort d'obtenir tel tiltre. Et sur ce que je disois … qu'ils m'en ont parlé, que ledict sieur empereur ne {voudroit} bailler icelui tiltre de son aucthorité sans y apeler de ses electeurs, lesquels y debvoient premier consentir, on m'a dict que lorsque Cosme duc de [Florence] fut créé grand duc de Tuscane, l'empereur seul lui donna tel tiltre de sa plaine aucthorité sans en rien communiquer ausdicts electeurs. De quoi j'ai pensé vous adviser afin de le [faire] entendre au Roy, pour prandre la dessus tele resolution qu'il lui plaira. Mais je vous prie qu'il ne se saiche de qui que ce soict que tel advis vienne de moi, pour ce que je me trouverois privé a l'advenir de sçavoir de teles nouvelles par la voie de ceulx du pape, lesquels encores je meterois en peine.

In this normalised text, `{word}` in braces is a guess for an unresolved word, given for the sense only and not counted (`voudroit`). "s'est adressé" normalises the decoded "et adressé"; "ausdicts" the decoded "ausdict".
