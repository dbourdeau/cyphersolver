# Kain (Qaen) to Isfahan, about 27 July 1915: reading

Letters from `decode.py` (reading key, with the two red-ink corrections of the page), divided into words by the
reader. Telegram German: no punctuation in the cipher, double letters sometimes written once, ü written u.
Punctuation and capitals below are editorial.

Marks: plain = sure (every cell fixed by two or more clear words, word unambiguous); *italic?* = probable;
`[...]` = unread (letters given in the table below).

> [...] und [...] ohne *Zwisch[enf]al[l]?* *eingetrof[f]en?* Sandte *Telegram[m]?* [...]. Angeblich *achtzig?*
> Kosaken, zwei Kanonen nach Turbat *vorgerückt?*. Ich ziehe Erkundigungen ein. Hier alles in Ordnung.
> *Fischer?*, Kain.

English:

> [...] and [...] arrived without incident(?). Sent telegram(?) [... name, probably Persian, ending -zadeh]. Reportedly
> eighty(?) Cossacks [and] two guns have advanced(?) to Turbat. I am making enquiries. All in order here.
> Fischer, Kain.

Turbat is probably Turbat-i Haidari, south of Meshed, and Kain the town of Qaen in southern Khorasan, where the
telegraph office was (inferred from geography, not stated in the text).

## Outside evidence (found after both readings were made)
- Same National Archives of India file, p. 62: Simla to the Consul Seistan, telegram 771-S, 4 Aug 1915: "send if possible
  the original or a copy of the cypher telegram sent by German called Fischer", referring to his telegram 152 of 28 July.
- Same National Archives of India file, p. 69: Simla to the Consul for Sistan and Kain, telegram 859 S., 21 Aug 1915:
  "Who was the person to whom German telegram from Fischer was sent?", referring to telegram 178 C. that covers these
  figures.
- Same file, p. 71: the Consul for Sistan and Kain to Simla, telegram 189-C, 24 Aug 1915 (received 27 Aug): the telegram
  "was addressed to German Consulate at Ispahan in the Persian language and not by name to any person"; he learns from
  Samsonoff (the Russian officer) "that the Russian authorities have decyphered it partly and that message contained a
  query as to what action should be taken if Cossacks were to attack". That Russian decipherment has not been found and
  was not used. It fits our reading only in part: the Cossacks are there, but our reading has no question; the nearest
  words are "Ich ziehe Erkundigungen ein" (I am making enquiries).
- Consul for Sistan and Kain, telegram P. No. 152 C., Birjand, 28 July 1915: "The German who sent a cypher message to
  Ispahan from Kain yesterday signed himself Fischer or a name somewhat similar" (India Office Records IOR/L/PS/10/473,
  f. 84v).
- Vice-Consul New's report on events at Kain, enclosed in the consul's No. 184 C. of 21 Aug 1915 (IOR/L/PS/10/490,
  ff. 217r-221r): the Germans sent one cipher telegram, to Isfahan, on the third day after their arrival; the Russian
  party that later reached Kain "consisted of 80 Cossacks".

## Word by word (27 words, 167 cells)

| # | letters | reading | status | why |
|---|---|---|---|---|
| 1 | EDE | [...] | unread | all cells well fixed; not a word as it stands (a clipped name or word?) |
| 2 | UND | und | sure | |
| 3 | HAHHAH | [...] | unread | cells well fixed (H 14 times, A 15 times); probably a name garbled in transmission |
| 4 | OHNE | ohne | sure | |
| 5 | ZWISCHAL | Zwisch[enf]al[l] | probable | "ohne Zwischenfall eingetroffen" is the stock phrase; three letters (ENF) and one L missing |
| 6 | EINGETROFEN | eingetrof[f]en | probable | a supplied letter (the double f written once), and cell 15 = F was set by reading after the run (the frozen solver gave M: EINGETROMEN); F fits row 1 of the grid (A C D E F K L M) and the outside evidence for FISCHER |
| 7 | SANDTE | sandte | sure | |
| 8 | TELEGRAM | Telegram[m] | probable | cell 18 occurs once; read M (the frozen solver gave P: TELEGRAP) |
| 9 | DJEFALSADEH | [...] | unread | -SADEH is the German spelling of Persian -zade; with cell 15 as M (the solver's value) it would be DJEMALSADEH (Jamalzadeh?); a guess |
| 10 | ANGEBLICH | angeblich | sure | |
| 11 | ACHTZIG | achtzig | probable | rests on the red-ink correction 83616 -> 82616 (typed: ACHTZI + cell 36) |
| 12 | KOSAKEN | Kosaken | sure | |
| 13 | ZWEI | zwei | sure | |
| 14 | KANONEN | Kanonen | sure | also settles the doubtful group 13231: the typed 3 gives KANONEN, a 2 would give KANOREN |
| 15 | NACH | nach | sure | |
| 16 | TURBAT | Turbat | sure | |
| 17 | VORGERUCKT | vorgerückt | probable | rests on the red-ink correction 26143 -> 26142 (typed: VORGENUCKT); cell 23 (V) occurs once |
| 18 | ICH | ich | sure | |
| 19 | ZIEHE | ziehe | sure | |
| 20 | ERKUNDIGUNGEN | Erkundigungen | sure | |
| 21 | EIN | ein | sure | |
| 22 | HIER | hier | sure | |
| 23 | ALLES | alles | sure | |
| 24 | IN | in | sure | |
| 25 | ORDNUNG | Ordnung | sure | |
| 26 | FISCHER | Fischer | probable | the signature; cell 15 = F was set by reading after the run (the frozen solver gave MISCHER). British telegrams of 28 July, 4 Aug and 21 Aug 1915 name the sender Fischer; a name confirmed from outside counts as probable, not read |
| 27 | KAIN | Kain | sure | |

## Count (strict)

- Sure: 18 of 27 words (66.7%); 96 of 167 cells (57.5%). EINGETROFEN and FISCHER rest on cell 15, which was changed by
  reading after the run, and EINGETROFEN also has a supplied letter, so both count as probable even though the outside
  evidence supports them.
- Sure and probable: 24 of 27 words (88.9%); 147 of 167 cells (88.0%).
- Unread: 3 words, 20 cells (EDE, HAHHAH, DJEFALSADEH).
- Under the repository's read bar (95% of words read as sense): read in part.

## Two readers

- Reader A: the AI agent that ran the solver, 12 Dec 2026, about 04:50 UTC.
- Reader B: a second AI agent (same model), given only the cell sequence, the frozen key and the two red-ink
  corrections as figure changes, no image and no other file, 12 Dec 2026, 04:55 UTC.
- They agree on every word above. They differed on one status (ACHTZIG; see below). Reader B proposed cell 15 = F and cell 18 = M independently, and noted
  that rows 1 and 3 of the grid then run in alphabetical order (A C D E F K L M / N O . S T . . Z) with the letters
  missing from them in row 2 (R U V W B G H I J). That pattern is an inference, not a key sheet.
- Reader B counted 103 cells in sure words because it counted ACHTZIG as sure; here it is probable, because it
  rests on a correction.
- A cold check by a third AI agent (Claude Opus 5.5, 12 Dec 2026) transcribed the page blind, recovered the same key
  with its own solver from its own transcription, and changed the count to the strict rule above.
- No person has checked the reading.
