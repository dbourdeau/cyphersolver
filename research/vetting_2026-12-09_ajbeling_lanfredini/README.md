# Vetting, ajbeling (2026-12-09)

Andrew Beling, with AI agents; the `by` field of [the vetting record](vetting.json) says which agent and model did which part. One lead.

| ID | Verdict | Why |
|---|---|---|
| 2379 | unvetted | The date, recipient and hand are settled, but the cipher is unread and the printed edition for these months has not appeared. |

## Lead 2379 · Lorenzo de' Medici to Giovanni Lanfredini, 18 November 1488

Mediceo avanti il Principato CXXXVII, doc. 504 (formerly 509), is the original letter, not an autograph minute as the lead says. The close on c. 509 bis r reads *Tenuta insino a questo dì 18* above the name *Lorenzo de' Medici*. The outer face (c. 509 bis v) carries the address to *Iohanni Lanfredino oratori Flor.* at Rome and an endorsement with 1488. Marcello Del Piazzo's 1956 calendar, no. 499, gives 18 November 1488, an original of two leaves, CXXXVII 504 ex 509, and the hand of ser Piero Dovizi, Lorenzo's secretary. Morandini's inventory gives the same date and places it at Florence. [c. 509r, with cipher](https://archiviodistatofirenze.cultura.gov.it/map/riproduzione/?id=133573) · [c. 509 bis r, close](https://archiviodistatofirenze.cultura.gov.it/map/riproduzione/?id=133575) · [c. 509 bis v, address](https://archiviodistatofirenze.cultura.gov.it/map/riproduzione/?id=133576) · [Del Piazzo 1956, no. 499](https://dgagaeta.cultura.gov.it/public/uploads/documents/Rassegna/5fcde52ca89ef.pdf#page=17) · [Morandini IV, p. 270](https://archiviodistatofirenze.cultura.gov.it/asfi/fileadmin/risorse/allegati_inventari_on_line/s16_inventario.pdf#page=270)

The cipher is plainly there: runs of signs written inline between clear words on about nine lines of c. 509r. No decipherment is written between the lines of c. 509r at the archive's largest size, 1,272 px, which is below the 1,500 px bar. c. 509v was not examined in this round.

The lead stays `unvetted` for three reasons:

- **No edition text exists yet.** The INSR edition of Lorenzo's letters goes from volume XII (to July 1488) to volume XV (from March 1489). Two printed sources are still to be compared with the letter: Del Piazzo's *Protocolli* (1955), p. 382, which the calendar cites for this letter, and Fabroni's *Laurentii Medicis Magnifici vita*, vol. II (1784), pp. 319–320, n. 191, which prints undated passages of Lorenzo to Lanfredini about Perugia and the Baglioni. [INSR volume list](https://www.insr.it/lettere-di-lorenzo-de-medici/) · [Fabroni, vol. II](https://archive.org/details/bub_gb_7_fF2mUKL4MC)
- **The images are below the resolution bar**, and one page was not examined.
- **No contemporary decipherment has been searched for** among Lanfredini's own papers.

Proposed corrections to the lead (`lead_updates` in the record): the date (18 November 1488), the title (original in Dovizi's hand, not an autograph minute), the shelfmark with old and new numbers, the status (not transcribed), the next step, and the folio note (the address is on c. 509 bis v, not 510 bis v; doc. 505 is the old 510). `vet.py --apply` writes only the note for an `unvetted` block, so these fields are offered for the maintainers to take or leave.

## What is left

- Test Gabbrielli's keys 16 (1485) and 23 (1486), both headed *Lanfredinus Johannes orator* ([headings](../../targets/florence1429/gabbrielli_vol1_headings.tsv), read by Brice Dudout), and the MAP LXXII 178–188 key sheets on the cipher runs.
- Look for Lanfredini's register copies or decipherments of Lorenzo's letters of 1487–89.
- Compare Fabroni n. 191 and the *Protocolli* p. 382 with the letter, and examine c. 509v.
- Morandini lists a second letter to Lanfredini two days earlier, CXXXVII 503 (16 November 1488), which was not compared.

The Florence archive viewer, the archive's inventory PDFs, the Del Piazzo PDF, archive.org and Cryptiana could all be opened. No images are included here.
