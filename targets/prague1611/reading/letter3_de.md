# Letter 3 (HHStA, Hausarchiv, Familienakten 2-3, fol. 5r): reading

The key output (`decryption/letter3_decode.tsv`) made into sentences, word for word in the cipher's order and spelling.
Marks as in `letter1_de.md`: `{Kaiser}` a code value from `key/key.tsv`; `{?word}` the key gives the word but one sign
is doubtful; `[word]` the key gives another letter or word and the word is taken from the decipherment of the time
(`transcriptions/decipherment_letter3.txt`); `[word?]` doubtful in the decipherment as well; `<...>` clear text in
the cipher block. u/v, i/j, y and doubled letters are not marked. Cold check of 10 Dec 2026: fifteen words that the key
does not give are marked `[word?]` (or changed from `{?word}`) because the decipherment's word there was read only by
readers who had seen the decode, and none of three blind readings of the German has it (`reading/letter3_words_judged.tsv`,
status gloss_probable, with the blind readings); they count as holes. Blind reading of 18 Dec 2026 (one AI reader given lines of the same hand from letters 1-2 with their text, not the
decode; `transcriptions/raw/blind_2026-12-18_L3.tsv`): five of the fifteen read as the reading has them (in, ins, es, disen, künftigen). At the round-18 review of PR #2905
(20 Dec 2026) the maintainers counted conservatively: in, ins and es (two short words and one read with context, from
one AI reader whose class failed the Kurrent exam) stay `[word?]`, holes; disen and künftigen stand. Thirteen stay `[word?]`. Word table with a note on every marked word:
`reading/letter3_words_judged.tsv` and `reading/letter3_words.tsv`.

[Von?] {?unseren} [ministris] wierdt dem {Kaiser} wenig zu [gemütlicher?] [versöhnung?] mit dem {König} {?geratten},
<malitia vel imprudentia in ca[usa] e[st]>. Ich fürcht, die practiken werden [kein?] {?endt} haben, dan [sich]
etliche [Herrn?] wol [darbey?] befinden. [Malart?] (code 15) hott [ein] feudum [in?] [Savoia] <70^m Δ> (with "d'oro"
written over the Δ) werdt erlangt. {Landgraf von Leuchtenberg} sol final pretendirn. {Landgraf von Leuchtenberg}
{?expedirt} alles allein, <wie man sagt>, uil [ohne] uorwisen des {Kaiser}. Er sähe [gern?], das der {Kaiser}
[ins?] reich zuge. Es [wirdt] {?andern} [jetzt] sehr schwer falen, [bey] [solcher?] [beschaffenheit] an diesem hoff
ferners [zu dienen?]; [es?] müst [einer?] schier endweder {?bey} den {Kaiser} <(quorundam culpa et adulatione)> oder den
[gantzen] {Haus Österreich} in ungnaden oder doch [suspicion] komen. Die union der andern {?länder} mit [disen] ist
auf [künftigen] [landtag] [differirt?].

Notes.
- `[Herrn?]`: the cipher has three signs that give "scr"; the decipherer struck a short word and wrote a word read as
  "Herrn" (probable). Open.
- `[Malart?]`: the code 15, rendered by the decipherer as a name read Malart or Malors. Probably Ernst von Mollart
  (Molart), from two printed reports of June-July 1611 (Chroust, *Briefe und Akten* vol. 9, nos. 251 and 268; NOTES).
  Still a hole.
- "final": the marquisate of Finale, which Leuchtenberg sought (same reports), not the adverb.
- "hott" is what the key gives (a dialect form of "hat"); the decipherer's word there is "hatt" or "soll".
- "wie man sagt" is written in clear German current hand inside the cipher block (line 6), not in cipher; the
  decipherer copies it. The key output for these three words (zkft mkmm ialys) is meaningless and is not counted.
- "70^m Δ" is clear (numerals and the sign for scudi, with "d'oro" above): 70,000 gold scudi.
- "in ca e^st" in the cipher block's clear Latin is read "in causa est" (two independent AI reviews of 28 Nov 2026 and
  this check).
