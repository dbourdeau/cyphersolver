# R1128 (Giuliano Caprile, Eger, to Bonaventura Pistofilo, 9 March 1519): read in part

Brice Dudout, 3 Dec 2026. Key `R1128_key_K08cifA.json`, transcription `R1128_transcription.txt`, unedited decryption
`R1128_decryption.txt` (all in this folder). Classes (Daniel's convention): plain = sure; {x} = probable; [x] = restored by
sense from a decoded frame; ‹…› = unresolved (decoded syllables that make no word). `[...]` = faded columns, no reading;
their extent in words is unknown line by line (see the count below for the estimate).

## The cipher text as sentences (Italian)

| l. | decryption (abridged: faded runs shown as …) | reading |
|---|---|---|
| 1 | me se r io s nn i bo r na mi ss a no mi na to de ra … a · l qua le … ro s … mi and … tra | meser [Ioanni] {Bornamissa} nominato de ‹ra…› [...] {quale} [...] {et} {contra} |
| 2 | u no a l tro pe r i l c he no n mi e pa r so te · po d … s ta co … pe … mo · ve … pa pe la | uno altro, per il che non mi è parso [tempo] [...] |
| 3 | ma se da ti c he si a no a l qua · to fa ro pro qua n pa ho di … pro ro d la pri … d · · c vos · | ma se {dati} che sia {no(n)} [alquanto], {farò} ‹pro quan pa ho› [...] |
| 4 | io mi ho la ss a to tra n s co rr e re pi u i n lo n m … ho … c ci … o re … re … m … do pa llo dat … | io mi ho lassato transcorrere più in ‹lonm…› [...] |
| 5 | co se c he a me so no o cc · n se pe n pi u i m po m ta n se et … c … a avi nn e r ge · | cose che a me sono ‹occ·nse› ‹pen› più ‹impo m ta…› [...] |
| 6 | i s ca pa n te a l cu na de que s ta mi a li tt e so a pro pa m … pe i … io di g … s di tt i | ‹i scapante› alcuna de questa mia {lite} ‹so a pro pa…› [...] |
| 7 | da que l ve ro et de vo te ss i mo su o no mi l se r vi to re … ho ci io li se he … ma · i · … s · | da quel vero et devotissimo suo [humil] servitore [...] |
| 8 | o i n a l tro c he la si de g ni co ma n da r mi c he n … m qua · … te ro se m pre | o in altro che la si degni comandarmi, che [...] {sempre} |
| 9 | pe r o ci di r la et se r pi r la | {però} ‹ci› dirla et ‹ser pir la› |

Line 1, end: `{et} {contra}` comes from Fable's pass F alone (see below); the decryption of our fused transcription there gives
"mi and … tra".

## English translation (same holes)

1 Messer [Ioanni] {Bornamissa}, named of ‹…› [...] which [...] {and} {against}
2 another, for which it did not seem to me [time] [...]
3 but if given that they be {not} [somewhat], {I shall} ‹…› [...]
4 I have let [the matter] run on longer ‹…› [...]
5 things that to me are ‹…› more ‹impo[rtant?]…› [...]
6 ‹…› any of this my {lawsuit} ‹…› [...]
7 from that true and most devoted [humble] servant of yours [...]
8 or in anything else that you may deign to command me, that [...] always
9 {however} ‹…› to say it and ‹…›

The clear part of the same leaf says Caprile writes in cipher because his adversary has intercepted his letters; "la causa mia"
and "l'adversario mio" there fit "mia {lite}" (l. 6) and "{et} {contra} uno altro" (l. 1-2). The cipher block ends with the
subscription formula (l. 7) and an offer of service (l. 8).

## What each class rests on
- **Sure**: every column decoded by the key, in a word the sense confirms. Line 1 {quale} and line 8 {sempre} were moved to
  sure on 3 Dec because all their columns are read alike by Opus pass B and Fable pass F (for *sempre* the first column was
  also confirmed by Brice on sign sheet 2511). Maintainer review, 3 Dec 2026: an agreement of two model passes is not a blind
  human call on the shapes (README Conventions, 25 Nov 2026), and a reading by Fable never moves a word to sure, so both stay
  **probable**.
- **Probable**: {Bornamissa} (decoded as is; a name, the Italian spelling of Bornemisza; identification with János Bornemisza
  not checked in a source); {dati}, {no(n)} (decoded, sense of the clause uncertain); {lite} (n/m m/q s/7 = li tt e; could be the
  start of "littere"); {però} (x/7 doubtful sign); {farò} (9/n = fa from the ASMo 19th-c. key sheet, Cifrario b. 8 fasc. 4,
  against our own key's weak "c"); {et} {contra}: Fable alone reads `s/m b/n 1/7 1/n 9r/7 9/a` = "mi ci et co n tra" at the end of
  line 1; pass B agrees on the bases n and on 9/a, not on the uppers 1 / 9r. **Independent reading by Fable (Anthropic API), not
  checked by a person.**
- **Restored**: [Ioanni] (a/7 is a weak cell: "io s nn i"; both our key and the 19th-c. sheet contradict the restored "a", so a
  prudent variant counts it unresolved); [tempo] (&/q never seen in training); [alquanto] (9r/q never seen; 9r = n on base 7);
  [humil] ("no mi l": the first column contradicts).
- **Unresolved**: the decoded fragments in ‹…›. Line 4 ‹lonm…›: the sign after "lon" is drawn as & (Brice's choice on sheet C09)
  but both Brice and Fable doubt it; read as u it gives [longo] (variant, not adopted).

## Count (95 % rule, words read by sense)
| part | sure | {probable} | [restored] | ‹unresolved› | sure only (read share) | read by sense |
|---|---|---|---|---|---|---|
| readable left part (75 words) | 51 | 6 | 4 | 14 | **68.0 %** | 61 = 81.3 % |
| whole letter (about 169 words, estimate) | 51 | 10 | 4 | about 104 | **about 30.2 %** | 65 = about 38.5 % |

Maintainer review, 3 Dec 2026: under the 19 Nov 2026 rule only sure words count as read, so the read share is the "sure
only" column; "read by sense" (sure + probable + restored) is given for comparison. *quale* and *sempre* are counted
probable (see above), which changes the whole-letter row only.

The whole-letter word count is an estimate from the length of the faded zone (columns per word in the readable part). The `[...]`
holes in the table are "extent unknown" line by line; together they hold about 104 words. Variant u at line 4 would add [longo]:
82.7 % and about 39.1 %. **Read in part.** The 95 % bar is out of reach: the core of the faded band (right half, lines 1-7) is
traces only; it needs a UV or raking-light photograph of the original.

## Not applied
- Two columns where B and F agree but Brice chose another shape on sheet 2511: L08 x 3135 (B = F [r], Brice [y]) and L04 x 1730
  (B = F 9/m, Brice 9/7). Brice's choice is kept. Neither carries a word.
- Six anchors of the readable part that Fable called "debatable": L01 [l] and L03 [a] kept (no alternative proposed); L04 &/7
  kept with a stronger doubt; L05 &/7 and L06 [a] set aside (Brice chose these shapes on sheet C09); L08 -/m not applied (the
  stroke may belong to the next column; no word results).
