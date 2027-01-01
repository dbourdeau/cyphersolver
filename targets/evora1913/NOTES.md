# Twelve code telegrams of Portuguese civil governors to the Minister of the Interior, February to April 1913

Status: read in part. 226 of 230 code groups have their word. Ten telegrams are complete; 4513 has 25 of 27 groups and 4514 has 6 of 8.
Key state: recovered. A printed code book of 1890 and one page rule.

Class since 1 Jan 2027: **read (at least 75% of the cipher words)**, by the thresholds of README Conventions; the counts are unchanged. Lines that cite the 95% bar are older.

Catalogue 4509-4520, one key. Solved by João Costa (joaocpst-code, issue #3318).

## The telegrams
The minister was Rodrigo José Rodrigues, and the telegrams are in his papers. The governors of Évora, Beja and Santarém report on syndicalist propaganda, arrests, a rural congress at Évora (5 to 7 April) and the closing of the Rural Association of Alpiarça. Code groups stand among words in clear.

| Catalogue | Shelfmark | Date | Sender | Groups | Texts |
|---|---|---|---|---|---|
| 4509 | [09515.007.003](https://casacomum.org/visualizador?cota=09515.007.003) | 24 February 1913 | Costa Cabral, Civil Governor of Évora | 32 of 32 | [Portuguese](readings/4509.md), [English](translations/4509.md) |
| 4510 | [09515.007.004](https://casacomum.org/visualizador?cota=09515.007.004) | 26 March 1913 | Costa Cabral, Civil Governor of Évora | 13 of 13 | [Portuguese](readings/4510.md), [English](translations/4510.md) |
| 4511 | [09515.007.006](https://casacomum.org/visualizador?cota=09515.007.006) | 27 March 1913 | José de Vilhena, acting Civil Governor of Beja | 18 of 18 | [Portuguese](readings/4511.md), [English](translations/4511.md) |
| 4512 | [09515.007.007](https://casacomum.org/visualizador?cota=09515.007.007) | 27 March 1913 | João Maria da Costa, Civil Governor of Santarém | 44 of 44 | [Portuguese](readings/4512.md), [English](translations/4512.md) |
| 4513 | [09515.007.008](https://casacomum.org/visualizador?cota=09515.007.008) | 28 March 1913 | Costa Cabral, Civil Governor of Évora | 25 of 27 | [Portuguese](readings/4513.md), [English](translations/4513.md) |
| 4514 | [09515.007.009](https://casacomum.org/visualizador?cota=09515.007.009) | 29 March 1913 | Costa Cabral, Civil Governor of Évora | 6 of 8 | [Portuguese](readings/4514.md), [English](translations/4514.md) |
| 4515 | [09515.007.010](https://casacomum.org/visualizador?cota=09515.007.010) | 30 March 1913 | Costa Cabral, Civil Governor of Évora | 10 of 10 | [Portuguese](readings/4515.md), [English](translations/4515.md) |
| 4516 | [09515.007.011](https://casacomum.org/visualizador?cota=09515.007.011) | 1 April 1913 | João Maria da Costa, Civil Governor of Santarém | 9 of 9 | [Portuguese](readings/4516.md), [English](translations/4516.md) |
| 4517 | [09515.007.012](https://casacomum.org/visualizador?cota=09515.007.012) | 1 April 1913 | Costa Cabral, Civil Governor of Évora | 17 of 17 | [Portuguese](readings/4517.md), [English](translations/4517.md) |
| 4518 | [09515.007.013](https://casacomum.org/visualizador?cota=09515.007.013) | 2 April 1913 | José Joaquim Gomes de Vilhena, acting Civil Governor of Beja | 29 of 29 | [Portuguese](readings/4518.md), [English](translations/4518.md) |
| 4519 | [09515.007.018](https://casacomum.org/visualizador?cota=09515.007.018) | 4 April 1913 | Costa Cabral, Civil Governor of Évora | 14 of 14 | [Portuguese](readings/4519.md), [English](translations/4519.md) |
| 4520 | [09515.007.015](https://casacomum.org/visualizador?cota=09515.007.015) | 5 April 1913 | Costa Cabral, Civil Governor of Évora | 9 of 9 | [Portuguese](readings/4520.md), [English](translations/4520.md) |

## The key
The book is the *Diccionario Cryptographico especialmente coordenado para a correspondencia official* (Lisbon, 1890), [on Google Books](https://books.google.com/books?id=zNuWr_gIfCoC): 100 numbered rows on a page, words on pp. 1-214, places on pp. 217-238.

For a group d1 d2 d3 d4 d5: page = 476 - 9 x (10 x d4 + d3) - d2, row = 10 x d1 + d5. Example: 97824 gives page 217, row 94, Alpiarça. The rule needs d2 to be 1 to 9.

Words that the book does not have are built from parts: 29034 98732 = Syndico + Lista (sindicalista), 04849 34947 03636 38938 = car + bo + nar + ia. An s or am after a group gives the plural or the verb ending in clear.

`key.tsv` holds the 191 different groups with a value. `python decode.py --check` applies the rule and counts.

## How it was checked
- The rule was run in a separate script by the maintainers: every group with a value gives the stated page and row.
- 131 of the groups were looked up on the pages of the book. All agree. One label was corrected: 98336 is row 96, Prompto.
- A few words written in pencil on the forms agree with the book: propaganda (07335), espera (45247), parada (53535), falar (26144), Carlos (84848), as copied by joaocpst-code.
- The words counted on each form (*palavras*) are 4 to 9 more than the words of the transcription, which leaves room for the address. In 4520 the difference is 15, so some clear words of that telegram may be missing or were charged twice.
- **The images were not seen by the maintainers.** Casa Comum does not admit AI agents.

## Transcription doubts
- 4513, 00030 - read: 00030; checked: decode (image not seen here); the rule gives no page.
- 4513, 38836 - read: 38836, second figure smudged; checked: decode (image not seen here); Intransigente, or Jogo if 35836.
- 4514, 14440 - read: 14440, underlined on the form; checked: decode (image not seen here); Destemido does not fit, 24440 is Destino.
- 4514, 58341 - read: 58341; checked: decode (image not seen here); Dominar does not fit, 58342 is Domingo, and the next day was a Sunday.

## Who read it before
No earlier reading is known. The minister's register 09515.009, which joaocpst-code names for the change of keys, was not checked.

## Remaining gaps
- 4513, groups 00030 and 38836 - blocker: illegible; a person should look at the form.
- 4514, groups 14440 and 58341 - blocker: illegible; slips of the sender or the clerk, kept as gaps.

## Escalation
- [x] siblings: all 12 telegrams share the key; the open groups do not come again.
- [x] clear-pages: no decipherment on the forms beyond a few pencil words.
- [x] known-keys: the rules of hintze1903 and sabugosa1910 use the same book with other page orders.
- [x] print: the code book is in print; no edition of the telegrams found.
- [x] key-rebuild: the rule gives a page and row to every group with a second figure above 0.
- [x] retry: the four open groups were tried with one figure changed; the likely words are given above and not counted.

## Provenance and licence
Transcriptions, key and Portuguese readings: joaocpst-code, issue #3318, CC BY 4.0, made with Antigravity (Gemini Neon). English translations and `decode.py`: the maintainers' AI agent. No image is included.
