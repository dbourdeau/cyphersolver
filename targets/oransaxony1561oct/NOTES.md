# William of Orange to August of Saxony, Breda, 24 October 1561: news from Spain and Navarre (Dresden, Loc. 9941/3, f. 266r-v)

Status: read. 66 of the 68 cipher words come from the key (97.1%). There are two holes, both listed below with their blockers.
Key state: recovered from the cipher text alone. No key and no decipherment of the time is known for this letter. The key is different from the one in the letters of 1561-1562 between Orange and August (WVO 58 and 74, and August's enclosure WVO 57, which OrjanLax345 solved in issue #3182). It is also different from the key of 1563-1566 (WVO 98, 124, 126 and 153; OrjanLax345 solved 126 in issue #3181).

**What was there before us, and what is new.**
- **An earlier reading very probably exists; we have not seen it and did not use it.** WVO summarizes this letter as "Berichten over Spanje en Frankrijk" (news about Spain and France). The clear text of the letter names neither Spain nor France: it holds the greeting, a promise made at Düsseldorf, the arrival at Breda on the 4th, good wishes, and, after the cipher, "Wurde sich aber etwas gewiss oder anders zutragen, des sollen E.Churf.G. von mir jederzeit verstendigt werden ... Datum Breda den 24 Octobris anno 61", with an autograph postscript about a recipe. Our images have no address leaf or endorsement. So whoever wrote the summary, or their source, knew what the cipher says.
  - The 20th-century copy in the Collectie Japikse (The Hague) is the likely source; this is our inference.
  - N. Japikse (ed.), *Correspondentie van Willem den Eerste*, I, 1551-1561 (The Hague 1934) covers the date. It was not seen. WVO cites it where it prints a letter (records 5109, 8246) and not for 53, so 53 is probably not printed there.
- **Ours is an independent reading**, made without that source. The summary also supports it from outside: the cipher gives news of Spain, then of France, in that order.
- WVO notes that part of the letter is in cipher and gives no solution and no edition. Groen van Prinsterer I does not print the letter.
- New from us: the key, recovered from the cipher alone; the German text of the passage; the English; and the count.
- Not in the catalogue: no entry or lead for this letter was found in `catalogue.json` or `research/leads.json`.

## The passage

> Of new tidings I have nothing to write this time, except that the Prince of Spain is to be married to his lord father's sister, and that they are to come over here to govern these lands; and then there is a common [rumour] that the Duke of Vendôme means to recover his kingdom of Navarre by agreement or by war. But it seems to me that, since the King of France is still so young, it [will] come to nothing.

German in `reading.md`, English in `translation.md`. [ ] marks the two holes. "They" is supplied (the German verb is plural, with no subject); "come over here" renders "hieruber ... khomen"; "sollen" may also mean "are said to". The cipher passage stands between clear German text. The clear text goes on: "Wurde sich aber etwas gewiss oder anders zutragen ...".

## How the cipher works
A simple substitution of German letters by figures and letter-like signs, written with few word gaps.
- Letters: 1 is e, 5 n, 7 u or v, x i, v r, 2 d, 3 a, 0 g, 4 c, 8 b, 9 f. A barred omega is h, a barred x t, a triangle o, a sigma-like loop l, a Z with an oblique stroke z, a sign like the female sign m, ε k, π p.
- Two, perhaps three, signs stand for s: a tall lambda, and a short lambda and a round-topped wedge that may be one shape. The pair "ist es" has the short lambda twice on f. 266r line 7 and the wedge twice on f. 266v line 2; the forms shade into each other, and the first reader and the checker each copied them as one. No effect on the reading.
- w is written as two u-signs (7 7).
- Many of the shapes are those of the key of 57 and 74, with other values (there 5 is h, 7 n, x u). `key.tsv` describes every sign and gives its evidence.

First words, f. 266r line 1 (sign names as in `transcription.txt`):

| cipher | 5 | 1 | x | 7 7 | 1 | v | zb | 1 | x | xb | xb | 7 | 5 | 0 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| key | n | e | i | w | e | r | z | e | i | t | t | u | n | g |

"Neiwer zeittung": of new tidings.

## How the key was found
- **Copies.** Reader E, an AI agent, copied the cipher blind. The first reader (below) made a second copy, not blind to the sense. The 14 places where they differ or were unsure were settled on the image, and the settled copy was frozen before solving (`verification/copies/`).
- **The first reader**, another AI agent, read the passage first, by hand, with a table of its own (`verification/first_reader/`).
- **A second agent then solved the frozen copy by script**, after having read the first reader's German text but not its table. It used simulated annealing from random keys, scored by German letter 4-grams from the German letters printed in Groen van Prinsterer I (`verification/solver/`).
  - Real text, 16 random starts: the best key, reached by several starts, reads German throughout (-2.455 a sign).
  - Shuffled signs, five runs of 8 starts each: -4.66 to -4.83 a sign, no German. Five runs of 16 starts each: best -4.659 to -4.834, no German.
  - A planted German text of the same length was recovered at 99.2% of letters.
  - The two tables agree on every value.
- **Reader E's blind copy before settling.** The same frozen solver (16 starts) gives the same key and the same German on reader E's copy as it stood before any settling (`verification/solver/solve_E_unsettled16.txt`, -2.405 a sign). All 22 sign names the two copies share get the same value. Reader E's two one-off shapes, 7c and y, which settling merged into 7 and x, get stray values there ("tuerden" for werden, "mach" for mich). So the reading depends neither on the first reader's copy nor on the settling.
- **The first reader and the solver are not independent of each other.** The first reader's copy is not blind to the sense, and the solver had read the first reader's German. The check below is by an agent that had solved nothing.
- Checked by an agent that had not solved it (its files are in `verification/second_check/`): fresh reader, not blind to the gist, blind to the key and the transcription; own copy of the same 364 signs (two doubtful places, no contradiction); own solver on another German corpus (Groen IV and Supplement) gives the same 21 values in 15 of 16 starts (-1.818 a sign; next solution -3.292, nonsense; shuffles -3.345 to -3.454; plant 100%); 66 of 68 confirmed, zw regieren included.
- **The maintainers' look at the scan** (22 December 2026). An AI agent, not a person, compared the thirteen lines of `transcription.txt` with the WVO scan and found no difference that changes a value. It knew the text.
- **How far the text fixes the key.** The checker's solver measured, for each sign, how much the score falls when its value is changed and all others are held (`verification/second_check/control_out.txt`). The weakest is 9 = f (2 places, Franckreich and furgang): b in its place costs only 5.3 units, so this value rests on the sense of those two words. Next are π = p (2 places, Printzen and Hispanien; 15.0) and 8 = b (5 places; 20.3). All other signs cost 23 or more. Every place of every sign gives a known word.

## What was happening
- **The letter.** Orange writes from Breda that he arrived there with his wife on the 4th, and passes on the news in cipher. In his own hand he adds a postscript: he sends the recipe herewith, and will send the bitch with the ferrets within three or four days (the checker's reading of the postscript; "hundin" and the word before it are quick readings).
- **The news is a report.** Orange passes on what he has heard: the Prince "is to" marry (sollen, which may also mean "is said to"), and the Navarre claim is "common talk"; the doubt about it is his own. The marriage never took place: Don Carlos never married.
- **Our identifications.** The text gives titles only; the names are ours, and the plans of 1561 behind them are not sourced here.
  - The Prince of Spain: Don Carlos, son of Philip II. His father's sister: presumably Juana of Austria, widowed Princess of Portugal.
  - "These lands": the Netherlands. That the Prince might be sent there was talk of the time: Philip II told the States General in 1559 that he might soon send the Prince his son to the Netherlands (Groen van Prinsterer, Archives I, p. 301, editor's note to letter XCIIIb, citing Gachard, Documents inédits I, p. 328). It says nothing of a marriage.
  - The Duke of Vendôme: Antoine de Bourbon, King of Navarre by marriage, who claimed Spanish Navarre.
  - The King of France: Charles IX, king since December 1560 and then eleven years old.
  - Places to look, not seen: L.-P. Gachard, *Don Carlos et Philippe II*; A. de Ruble, *Antoine de Bourbon et Jeanne d'Albret*; Calendar of State Papers, Venice, vol. VII.

## Count
`count_words.py`, output in `COUNTS.json`; word by word in `alignment.tsv`.

| | words of 68 |
|---|---|
| by the key | **66 (97.1%)** |
| holes | 2: geschre[i], werd[e] |

- The rule: every sign of the word has its value in `key.tsv`, and the values joined spell the word as the reading has it (case, u/v and i/j aside).
- "zw regieren" (f. 266r line 6): zw is zu, as the clerk also writes it in the clear text of the letter ("alhie zw Breda"); read by key.
- `docs/_replay.py` gives the same 66 of 68.

**Statistical test** (`docs/_validate.py`, `validation.tsv`, model de-1500s): pass. The key scores -2.008 a letter; 200 random keys average -6.573, and the best key fitted to shuffled signs reaches -3.842. The signs of the two hole words are left out (342 signs tested). This test uses the repository's German model, not the solver's; it is a weaker control, since the key was itself found with a language model.

## Who read it before
- **August of Saxony** held the key and presumably read the passage.
- **An earlier reading very probably exists.** WVO's record says "Een gedeelte van de brief is in cijferschrift" and gives no solution and no edition. Its summary ("Berichten over Spanje en Frankrijk") cannot rest on the clear text, which names neither (see the top of this file). Its maker, or their source, knew the sense of the cipher.
- **Not seen.** The copy in the Collectie Japikse (The Hague, 20th century), the likely source (our inference). N. Japikse, *Correspondentie van Willem den Eerste*, I (1934), probably without 53 (WVO does not cite it for 53). Also not seen: Rachfahl, Blok and Kolligs, and the live DECODE site.
- **Not found** in Groen van Prinsterer, Archives, 1st series I (searched in full text). The first reader searched it for Vandosme, Navarre and the Prince of Spain.

## Transcription doubts
Two copies, reader E's (blind) and the first reader's (not blind to the sense), and a third by the checker (`verification/second_check/my_copy.txt`, the same 364 signs; it differs only at the two places noted below); 14 places were settled on the image before solving (`verification/copies/SETTLED.md`, sign numbers without points and gaps). Thirteen were settled and give known words; the fourteenth (`??`) could not be settled. The t-sign at the end of "geschre[i]" was not in doubt in either copy and is listed because it makes a hole.
- `lam`, f. 266r line 6 sign 29 ("sollen") and line 8 sign 25 ("Vandosmen") - read: s; checked: image, decode, independent transcription (reader E's blind copy). A tall lambda with a hooked top, as the first reader read it (reader E: lamS/lam?).
- `lamS`, f. 266r line 7 sign 28 ("es") - read: s; checked: image, decode, independent transcription (reader E's blind copy). A short lambda at x-height, as reader E read it; the checker's own copy has a tall lambda with a query here. Both are s.
- `lam`, f. 266v line 2 sign 10 ("so") - read: s; checked: image, decode, independent transcription (reader E's blind copy). A hooked lambda, not x; the x's of that line have curled ends.
- `sig`, f. 266r line 6 sign 32 ("sollen") and line 8 sign 5 ("wolle") - read: l; checked: image, decode, independent transcription (reader E's blind copy). The second sign of a doubled pair, with a smaller loop (reader E: sig/6?).
- `7`, f. 266r line 5 sign 16 ("werden"; reader E 7c/7?) and f. 266v line 3 signs 10-11 ("gewinnen"; reader E 7/zb?) - read: u; checked: image, decode, independent transcription (reader E's blind copy).
- `x`, f. 266r line 7 sign 8 ("ein") and line 10 sign 26 ("Mich"); `v`, line 9 sign 19 ("Navarra", under a brown blot); `2`, f. 266v line 1 sign 18 ("der") - read: i, i, r, d; checked: image, decode, independent transcription (reader E's blind copy).
- `xb`, f. 266r line 7, last sign of "geschre[i]" - read: t; checked: image, decode, independent transcription (reader E's blind copy). Both copies have the bar; the sense wants i. Counted as a hole.
- `??`, f. 266v line 2 sign 26, after "werd" - read: *werd[e]*; checked: image, decode, independent transcription (reader E's blind copy). A flagged stroke like the page's 1 (e), with ascenders from the line below running into it; reader E wrote 1/7. Probably e, not certain; the checker first wrote x? and, enlarged, also judges it a 1 (e). Counted as a hole.

## Remaining gaps
- *geschrei* (f. 266r line 7): the last sign is the t-sign; both copies see its bar - blocker: needs-physical-access. The original in Dresden, or a better image, would show whether the bar is a pen stroke.
- *werde* (f. 266v line 2): the sign after "werd" is probably e, not certain; ascenders of the German below run into it - blocker: needs-physical-access. The original would show it.

## Escalation
- [x] siblings: 57, 58 and 74 (1561-1562) are in another key, and so are 98, 124 and 153 (1563-1566). 71 has no cipher, per the agent that checked 57 and 126.
- [x] clear-pages: the clear text of the letter looked at, before and after the cipher. No decipherment on the leaf.
- [x] print: Groen van Prinsterer I. Others are listed above as not seen.
- [x] known-keys: none found.
- [x] key-rebuild: done from the cipher alone, by hand (the first reader) and by script (the solver), with the same result; the solver gives it again on reader E's unsettled blind copy.
- [x] retry: the doubtful signs looked at again on enlarged images (22 December 2026).
- [x] check: Checked by an agent that had not solved it (its files are in `verification/second_check/`): fresh reader, not blind to the gist, blind to the key and the transcription; own copy of the same 364 signs (two doubtful places, no contradiction); own solver on another German corpus (Groen IV and Supplement) gives the same 21 values in 15 of 16 starts (-1.818 a sign; next solution -3.292, nonsense; shuffles -3.345 to -3.454; plant 100%); 66 of 68 confirmed, zw regieren included.

## Tools and models
AI agents under Andrew Beling's direction did the work: reader E's copy, the solver and the count (Claude Opus 5.5), and the first reader's copy and its reading by hand (Claude Opus 5.6); the check by an agent that had not solved it was made by a Claude Opus 5.6 agent. No person has checked the image, the reading or the translation.
- Scripts: `decode.py` (key applied to the transcription), `count_words.py`, `replay.py` (adapter for `docs/_replay.py`), `validation.tsv` with `docs/_validate.py`.
- The solver: `verification/solver/solve.py` and `lm_de.py`.
- The first reader's table: `verification/first_reader/decode_53.py`.

## Sources
- Briefwisseling van Willem van Oranje (WVO), Huygens Instituut: letter 53, https://resources.huygens.knaw.nl/wvo/app/brief?nr=53 (scan of the Dresden original).
- G. Groen van Prinsterer, Archives ou correspondance inédite de la Maison d'Orange-Nassau, 1st series, vol. I (2nd ed., Leiden 1841): the German letters in it are the corpus of the solver's language model.

## Provenance and licence
Images: Sächsisches Hauptstaatsarchiv Dresden, through the WVO edition of the Huygens Instituut; not included here. Key, reading, translation and notes: Andrew Beling (ajbeling), with AI agents.
