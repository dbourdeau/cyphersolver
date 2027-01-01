# Berlin slav. 22 (Wuk 49), f. 275v: dotted-numeral note

By Claude Code, 31 Dec 2026. The leaf was not seen. Everything rests on one printed page.

## Source

M. N. Speranskij, *Tajnopis' v jugo-slavjanskich i russkich pamjatnikach pis'ma* (Leningrad 1929), p. 53, item 7 (archive.org `1929_20241229`, page image 54, seen enlarged). He took it from Yatsimirskij's description of Slavonic manuscripts in foreign libraries, p. 302 (not seen). Speranskij calls the book a Serbian church Typikon of 1331, and the note 17th-century.

## Ciphertext as printed

`л̇з̇к̇ѕ̣тк̣  ѯ̈п̣ȯъ  з̇ѡа̇п̑ѕ̣тѳ̣ћъ`

Speranskij repeats the second word in his comment, with the same marks: two dots over ѯ, one under п, one over о.

## Rule and reading

A dot above adds one unit of the letter's own rank (1, 10 or 100); a dot below takes one away. A letter without a dot stands for itself.

| Printed | Mark | Sum | Plain |
| --- | --- | --- | --- |
| л | dot above | 30+10 | м |
| з | dot above | 7+1 | и |
| к | dot above | 20+10 | л |
| ѕ | dot below | 6−1 | е |
| т | none | 300 | т |
| к | dot below | 20−10 | і |
| ѯ | two dots above | 60+20 | п |
| п | dot below | 80−10 | о |
| о | dot above | 70+10 | п |
| ъ | none | - | ъ |
| з | dot above | 7+1 | и |
| ѡ | none | 800 | ѡ |
| а | dot above | 1+1 | в |
| п | **arch above, not a dot** | 80+10 | ч |
| ѕ | dot below | 6−1 | е |
| т | none | 300 | т |
| ѳ (see below) | dot below | 9−1 | и |
| ћ | none | - | ћ |
| ъ | none | - | ъ |

**милеті попъ иѡвчетићъ**: "Mileti (Miletije?), priest, Jovčetić".

Speranskij read only "попъ", with "perhaps", and thought that the end might follow the same system.

## Checks

`scripts/berlin22.py`:

- With the 13 marks shuffled among the marked letters, "поп" comes out in 1,969 of 100,000 runs, and "поп" with "тић" in 787. This control was made after the reading was known, and Speranskij had already found "попъ".
- With the dots reversed (above takes away) nothing is readable: `кѕізтл мчѯъ ѕѡ?озтіћъ`.

## Uncertain

1. **The arch over п in the third word.** Taken as a dot it gives ч. Taken as an ordinary accent it gives `иѡвпетићъ`, which is no name known to me.
2. **The round letter with two feet** near the end. The same type stands for ѳ in Speranskij's Sofia 548 and Vienna 127 (it must give а there), but he also uses it in a clear word where only д fits ("париндиюл", p. 54). As ѳ it gives и; as д it would give г, `иѡвчетгћъ`.
3. **Two dots over ѯ.** One dot would give о, not п. The print has two, twice.
4. **The name.** "Милеті" may be short for Miletije. "Jovčetić" was not found in any source.
5. The type may misplace marks. Only the leaf can settle points 1-3.

## Earlier readings looked for

- Stojanović, *Zapisi* I-IV: OCR searched for the shelfmark, 1331, "Јовчет-", "Милет-". He prints notes from many Berlin manuscripts, but this one was not found. The OCR is poor, so this is weak.
- Not online by the permitted routes, so not checked: Kostić, *Glas* 92 (1913); Yatsimirskij p. 302; Matthes's Berlin catalogue; Jagić on the Berlin manuscripts. Zapisi V-VI are not on archive.org.
- Two web searches: nothing.

**Before calling the reading new, Kostić 1913 and Matthes must be seen.**
