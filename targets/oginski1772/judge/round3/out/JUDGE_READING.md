# Blind strict judge: Letters F, G, H (judge_oginski3), 4 Dec 2026

Scope: first 120 groups of F and G; all 87 of H. Every row judged by `scripts/judge.py` (python3 -I), which aborts on any unjudged non-null row. Counts cross-checked with `cut | sort | uniq -c` on the output TSVs (same figures).
Rule applied: a word needing letters added/removed/changed, or with a hole or two or more doubtful groups, is P or N throughout, never S. Punctuation groups (; , . :) scored S where they fall at a real clause boundary.

## Counts and arithmetic

| Letter | Rows | S | P | N | NULL | Row check | Strict = S/(S+P+N) |
|---|---|---|---|---|---|---|---|
| F | 120 | 78 | 21 | 8 | 13 | 78+21+8+13 = 120 | 78/(78+21+8) = 78/107 = 72.9% |
| G | 120 | 78 | 27 | 3 | 12 | 78+27+3+12 = 120 | 78/(78+27+3) = 78/108 = 72.2% |
| H | 87 | 0 | 11 | 17 | 59 | 0+11+17+59 = 87 | 0/(0+11+17) = 0/28 = 0.0% |
| All | 327 | 156 | 59 | 28 | 84 | 156+59+28+84 = 327 | 156/243 = 64.2% |

Punctuation sensitivity: F has 2 punctuation S (F047, F074); G has 5 (G037, G062, G079, G096, G119). Excluding them: F 76/105 = 72.4%, G 73/103 = 70.9%.

## Letter F (Sept 1772)

Reading: Są wyrazone [?zamysły] [eh] względem Prussy [?naszy...] doszły mię w całości ale {clear: Tacyta tom pierwszy...} JchmcPanowie Konfederaci daremnie się [?bie... y inno...] [...]; ale to gorzey, że o [?powszechne] interessa nie dbaią y one psuią; onegday Poseł Francuski mi kazał donieść, że iuż [?względem] [...] użył [?sposobów] [?żeby] interregnum rewokowano, y że z tym [?wybić...]

English: The [?designs] ... regarding Prussia [?of ours ...] reached me in full, but ... The Confederate gentlemen vainly [...]; but worse, they care nothing for the common interests and spoil them; the day before yesterday the French envoy bade me report that he has already [...] used [?means] so that the interregnum be revoked, and that with this [...]

Credited as sense (S): są, wyrazone, względem, Prussy, doszły, mię, w, całości, ale (x2), JchmcPanowie, Konfederaci, daremnie, się, gorzey, że (x3), o, interessa, nie, dbaią, y (x2), one, psuią, onegday, Poseł, Francuski, mi, kazał, donieść, iuż, użył, interregnum, rewokowano, z, tym, to.

Not credited: F006-F008 za/myśl/y (zamysły not secured; myśl gives ś), F013-F015 naszy+hole, F038-F046 "bi e y in no [...]a łu eh ą" (no word found), F056-F059 [po]w sze [...]a ne (restored + hole), F092-F094 względe i [...]a, F098-F099 sposób+ow, F100 zęby, F118-F120 wy bi c (runs past 120).

## Letter G (June 1772)

Reading: od [?Nayiaśnieyszego] Pana z Duplikatami, ale [?ten] ostatek niepodobny [?o] [?przez] [?omyłkę] [?było] naznaczone [?takie, że] Numero 14 {clear...} JMPani Salmour. Ia z tego [?mieysca] do tey pory nic pomyślnego donieść ieszcze nie umiem; a równie [?szarpania] kraiu bardzo [?się] lękam, [?który] wcale teraz od [?Moskwy] y dependuie; bo Austryacy biorą nie [?dla tego], że [?chcą], ale [?dla] tego, że [?muszą].

English: from the Most Serene [Lord] with duplicates, but the last one unlike [...], [?by mistake] [?was] marked [?so] that Number 14 ... Madame Salmour. From here I can so far report nothing favourable; and I greatly fear the [?tearing apart] of the country, which now wholly depends on Moscow; for the Austrians take not because they [?want] to, but because they [?must].

Credited as sense (S): od, Pana, z (x2), Duplikatami, ale (x2), ostatek, niepodobny, naznaczone, Numero 14, JMPani Salmour, ia, tego (x2), do, tey, pory, nic, pomyślnego, donieść, ieszcze, nie (x2), umiem, a, równie, kraiu, bardzo, lękam, wcale, teraz, od, y, dependuie, bo, Austryacy, biorą, że (x2).

## Letter H (May 1774)

No running text. 59 of 87 groups are nulls; the rest are isolated whole-word entries (Uleyma albo Duchowieństwo Tureckie, Drewitz, zdrowy, żywość, Saldern Poseł, Marienwerder albo Kwidzyn, Aprilis, biegły, zatym, appetyt, Hrabia Finckenstein) separated by nulls and stray syllables (k, nę, bri, bry, cho, s, a, n, bru) plus three [?]. The whole words are period-plausible but form no clause: P. Fragments, [?] and the lone ":" : N. The pattern (high null share, words with no connecting syllables) suggests the null set or key for H is wrong, not a readable text.

## Groups whose values look wrong

- "eh" (F010, F045, G006): reads as a misread "ch" (G005+G006 Nayiaśnieyszy+ch).
- F007 myśl: gives zamyśly; expected a "mysł"/"sły" value for zamysły.
- F092 względe: lacks m (względem).
- F098 sposób + F099 ow: sposobów wants "sposob".
- F100 zęby: should be żeby.
- G014 te: expected ten.
- G020 omylny: przez omyłkę wants "omył"; "ny" is surplus.
- G042-G043 miey+ca: s missing (mieysca).
- G067 szę: expected sza (szarpania).
- G075 sią: expected się.
- G089 Moskwa: case should be Moskwy (may be an uninflected codeword).
- G106 dla czego + G107 tę: expected "dla tego"; G113 dla czego likewise for "dla".
- G117 muszę + G118 ą: expected muszą.
- Holes with no value: F015, F043, F058, F094, G022, G110; restored brackets F056 [po], G019 [p].
- Letter H as a whole (see above).
