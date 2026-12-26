# Acrostics in early printed verse (EEBO-TCP), December 2026

Three messages in the first letters of verse lines, found by Joshua Farrow with Claude in a scan of the line initials of 32,526 early English books (issues #4231, #4232 and #4248, 26 Dec 2026, CC BY 4.0). They are acrostics. They have no key and are not ciphers, so they have no target folder, no catalogue entry and no row in the results.

| book | place | letters | text |
|---|---|---|---|
| Walter Darell, *A short discourse of the life of Servingmen*, London 1578 (TCP A19848) | "W. D. to his friends, exhorting them to beware in time", all 56 lines | 56 | MI BRINGING UP HATH BIN IN COURT / WHERE NAUGHT I SAWE BUT VAIN DISPORT |
| I. F., *King Iames his welcome to London*, London 1603 (TCP A00663, STC 10798) | the section "Haile then King Iames", all 48 lines | 48 | HENRIE THOMAS EDWARD IANE E R SVSANN IOHANNES FORDES ALL L |
| Thomas Collins, *The Teares of Love*, London 1615 (TCP A19156) | pp. 39-40, 40 lines in a row | 40 | IANE WEST AND IOHN CVRWIN AR CANDIDA AND CORAVIN |

`initials.tsv` lists every line; `check.py` rebuilds the letters from the TCP files.

## Deliberate or chance?

Deliberate, all three. Every line counts, one after the other, and no letter is chosen, left out or changed. The only freedom is where to start and I = J, U = V. In 1578 and 1603 there is not even a free start: the acrostic fills one whole poem and one whole section. With the letter frequencies of each book, the chance of the string at one given place is about 1 in 10^73, 10^65 and 10^55; 8.3 million lines of verse cannot make up for that. As a control, a letter model (three letters at a time, trained on the verse of the three books) scored all other stretches of the same length in these books, about 2,100 each: the best came to -3.27, -3.19 and -3.07 per letter, against -2.44, -2.54 and -2.41 for the acrostics.

## What follows from them

- **Collins.** The sentence says that Jane West and John Curwin are the poem's Candida and Coravin. J. P. Collier (1866) thought Coravin could perhaps no longer be named. Who the two were is open.
- **Darell.** The couplet is about the author: brought up at court, and nothing seen there but vain amusement. Another poem in the same set spells WALTER DARELL in its 12 lines.
- **I. F.** The letters and the intention are certain. That they name the family of the playwright John Ford (Thomas; Henry, Edward, Jane; Elizabeth, Richard, Susan) and that he wrote the poem is a proposal of the contributor. It fits I. F. on the title page. The names are common ones, no other Ford family was checked, and E R may be Elizabeth Regina: the two lines name "Elizabeth" and "Richard the third". Catalogues give John Fenton or John Ferrers.

## Checked and not checked

An AI agent for the maintainers rebuilt the letters from the TCP files and ran the control (26 Dec 2026). A web search found no earlier notice of any of the three. Not seen: the Oxford DNB articles on Collins and Ford, May and Ringler's *Elizabethan Poetry* entry for Darell, the *Collected Works of John Ford* (2012), Vivian's *Visitations of Devon*. So "first" is not claimed. No person has checked this.
