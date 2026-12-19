# Juan Manuel to Charles V, Rome, 13 August 1521

Status: in progress — key matched and text deciphered in part; not a finished reading.

Andrew Beling, with AI agents. Biblioteca Nacional de España, MSS/20212/61/5, ff. 16r–17r: https://bnedigital.bne.es/bd/card?oid=0000186690. Letter 5 is a different cipher from the 1496–1497 letters in pull request 757. No changes to their target folders.

## What changed in this continuation

The published key is Olga Kolosova's Cifra 2 in El lenguaje secreto de la diplomacia de Carlos V (1521–1527), Universitat de València, defended 2017, TESEO O454374: https://aplicaciones.ciencia.gob.es/teseo/ (search record O454374). Alphabet p. 158; code list pp. 184–188. The full 858-page thesis is distinct from the 148-page master's deposit at https://hdl.handle.net/10550/66216. The full text extraction's cover itself says May 2016; the 2017 date refers to the doctorate record. No explicit licence or permission to reproduce the table was found in the full extracted text. This is not evidence of an open licence.

The verifier's list was checked on saved page images: es is soy; mil accepts pbp/pop under the frozen fixes plan (pop probable); me remains pae, whose final open loop differs from the descending x examples. No equivalence with pak or par is assumed. k-initial and r-initial series remain separate. pef = lo, ru = se and red = Vuestra Majestad are Kolosova's values, not additions by this project. Only the unlisted sign S31 = c is our addition, counted separately. We do not add a value to S08. The letter's clear title is Vuestra Alteza; the code expansion is left as her Vuestra Majestad.

## Fresh blind reading and what did not close

The unfinished H1 pass was replaced by a fresh independent blind AI reader of the same 27-line, value-free pack. H2's earlier file was withheld. Both raw files are included. They agree at only **4 of 34 target positions**; 30 remain holes. Most kek-family places split ker/kek; most pak-family places split par/pak. At f. 16r line 26 H1 gives ru, H2 rv: **open**, not silently changed to si because the sentence wants it. The four closures are A10:17 pak, B12:16 keg, C02:11 par and C06:11 kap. `helper_comparison.tsv` records every comparison and group number; no reader blank deletes a position.

Round two's original pair agreement was 81.0%, 87.2%, 88.4% by page; its third-reader closures reached 94.6%, 96.4%, 99.2%, but included the erroneous k=r normalisation. The new correction supersedes those closures at the listed targets. Any S42 position and the recorded S42/S36 splits are retained as g/r. Dictionary resolution belongs only in the third column; it is not blind transcription.

## Scripted count and its limits

`readshare.py` applies the frozen fixes rule to the 506 existing word spans, without using the old K/O/U judgments. Corpus inputs: Pulgar (Valencia 1780, Internet Archive bub_gb_RB9nAr9N5AkC), Zurita (1580, bub_gb_XgWt5lHz3_MC), and the permitted model package's two 1496 readings with bracketed material removed. The inaccessible 1497 supplement was omitted to obey the read allowlist. Pulgar words occur at least once, Zurita words twice. Period-spelling folds, names and numbers are specified in the frozen plan. All inputs and script were hashed before the count.

| Page | Fixed word spans | Her key alone | Plus our c | Plus g/r resolved by dictionary |
|---|---:|---:|---:|---:|
| 16r | 232 | 142 | 146 | 149 |
| 16v | 217 | 146 | 148 | 152 |
| 17r | 57 | 39 | 39 | 39 |
| Total | 506 | 327 (64.6%) | 333 (65.8%) | 340 (67.2%) |

**These are script-eligible words, not 327 independently confirmed words of coherent prose.** Eight of the first-column words require the wider spelling folds. The OCR lexicon admits false friends or fragments such as ssecho and ae; the English rendering flags them instead of pretending they make sense. Accordingly no headline fraction_read is asserted in the profile. The earlier hand count was 270/506 (53.4%); the verifier's approximately 239/506 (47%) was an estimate from 53/60 sampled words, not a new complete count. Corrected code coverage and different lexical rules explain why this deterministic count rises even as blind closures become more cautious. It does not overturn the verifier's warning about word-list acceptance versus reading.

The 506-span mapping also omits **nine cipher positions**: A01:1, A04:15, A13:0, A22:25, B05:1, B06:10, B20:0, B20:2, B27:0. Some may be paragraph markers, but this audit does not assign them meanings or silently remove them. They remain in the complete transcription and `inputs/unassigned_positions.json`. Until their role is settled, 506 is a comparison denominator, not a verified complete-letter denominator.

## Tests preserved, no new test

Round one (plan SHA256 71df1f0ec930d07feb3dee3f352a42f47b916a428be5ec2a4926bbfe1ec8226c): alphabet trigrams PASS −3.627 against all 1,000 permuted tables (max −4.338) and period mark −3.850; word share PASS 0.520 against 0.479; code-context score MISS −3.068 against the permutation 99th percentile −3.058. Tests of other keys missed or produced no result. Scripts were written after readers returned, disclosed in the verification.

Round two (plan SHA256 ba1c01f7e245ac9bb6c9609c61809eba42b2534d23bcd9f8bf150209dfb0b7df): held-out f.16r contextual checks passed lo, se, title and S31=c; ru=y and rer=parece missed; the remaining proposals had no result. The worker had already seen an earlier decode of the held-out page, especially ru and pif contexts. Three purported additions were later identified as Kolosova's own values. These judgments are preserved, not relabelled as clean independent tests.

Independent verification (plan SHA256 64abd7794774f61f1b3a49cbe82daaec217d222e2445a3b609deca4cd56715c8): letter-pattern score −2.257 beats every one of 1,000 shuffled tables (max −2.442) but misses the prescribed Pulgar Castilian mark −2.195. Word share 0.804 misses 0.912 despite beating all shuffled tables. Code-context score −184.3 passes the permutation 99th percentile −217.5. Matching another author's distribution afterward does not erase a pre-set miss. The new fix round is a deterministic transcription/count audit, not a fourth key test.

## Texts and content

Complete transcription, mechanical output, marked diplomatic output, spelling-normalised output and an AI agent's English rendering are supplied. The latter intentionally retains broken syntax and holes. The three count columns and every group occurrence are available in `words.tsv` and `code_contexts.tsv`. Clear passages are excluded from the count; cipher fragments are never filled by the historical parallel.

Secure stretches concern letters from Verona, Swiss and German troops, the Venetians' passage restrictions, money in Zurich, the Fuggers, and dispatching letters. Innsbruck and several connecting clauses depend on the separately marked g/r choices or open groups. Bergenroth nos. 352, 356 and 357 (15, 27 and 31 August) and Sanuto vol. 31 support the subject matter, not individual code values. The arrest of a courier is in the 15 August letter, not something this 13 August decode independently establishes.

## Prior work and what is still unchecked

Earlier source-by-source work checked Bergenroth's Calendar of State Papers Spain vol.2 for August 1521, the Supplement and Further Supplement; Laiglesia 1918 vol.3's Salazar A-21 list; CODOIN vol.26; Internet Archive searches for the date; Cryptiana's AlonsoSanchez.htm and spanish2C.htm; Kolosova's thesis and the public repository. No 13 August reading was found. The thesis uses four February–March 1521 RAH letters; no MSS/20212/61/5 occurrence found. Her alphabet fits this later letter, extending the documented date range of this cipher in the evidence checked.

Satoshi Tomokiyo's AlonsoSanchez.htm (first posted 6 September 2025) also reconstructs Juan Manuel's 1522 cipher from RAH R9499–R9529. Where its code list overlaps this letter's codes the values differ (pef = me there; Kolosova's Cifra 2 gives lo, which this letter's context supports), so the 1522 table was not used here. A full comparison is open; its sab = gasta? is noted as an untested suggestion for an unread group.

Still unchecked: Kolosova's 2024 book, other CODOIN volumes, Salazar y Castro and Gayangos catalogues, the BNE bibliography, Gachard's Correspondance de Charles-Quint et d'Adrien VI, Letters and Papers of Henry VIII, and Sanuto 30/32. Novelty remains a bounded search result.

## Remaining gaps
- The 30 fresh-reader disagreements and other holes — blocker: illegible; human image review needed.
- Unlisted or doubtful codes and S08 — blocker: open-codes; no meaning fitted by sense.
- g/r positions — blocker: illegible; dictionary-derived resolutions are a separate nonblind layer.
- Nine unassigned cipher positions — blocker: not-attempted; their role and the complete-word denominator remain to be settled. This deliberately prevents a finished partial-reading claim.

## Escalation
- [x] siblings: the volume's other letters checked in earlier rounds; letter 7 is a different system.
- [x] clear-pages: no decipherment on the BNE letter; clear passages do not give a complete parallel.
- [x] known-keys: Kolosova's Cifra 2 matched; other tables tested and misses preserved.
- [x] print: bounded sources and outstanding searches above.
- [x] key-rebuild: no new meaning fitted; only S31=c carried separately from the earlier checked proposal.
- [x] retry: blind repeat left most disputed groups open. Next manuscript is **Real Academia de la Historia, Salazar A-21, Juan Manuel to Charles V, 15 August 1521**. [Bergenroth no.352](https://www.british-history.ac.uk/cal-state-papers/spain/vol2/pp360-374) cites ff.111–114 and explicitly describes an autograph cipher with contemporary deciphering. [Laiglesia, Estudios históricos, vol.3 (1918)](https://archive.org/details/estudioshistoric03laig), p.258, independently locates the letter at f.111 and its decipherment at f.114; both numbers were checked against the printed page image. Ask for the **complete letter and complete accompanying decipherment**, including any continuation, rather than assuming the decipherment ends at f.114. No manuscript image was located in the public RAH catalogue: the writer/year query returned zero, and the writer-only query returned 52 unrelated or insufficiently described results. This does not establish that the manuscript is undigitised.

Two fallback pairs in the same volume were verified against Laiglesia's printed pages: Juan Manuel, 7 August 1521, cipher at f.92 and decipherment at f.96 (p.178); 29 August 1521, cipher at f.120 and decipherment at f.124 (p.179). These are already deciphered comparison documents, not new unread leads. Their actual cipher systems and completeness remain unverified. Start with the 15 August pair before requesting more material; compare its text with the BNE 13 August letter before drawing conclusions about shared values or novelty. No new manuscript request has been sent.

## Published key and reproducibility

The published table is **not included**. Run `python -I readshare.py /external/path/external_key.json OUTPUT_DIRECTORY` with a separately supplied transcription matching `external_key.sha256`. The hash identifies the exact local input; it does not grant permission to reproduce the source. The packaged code-context table omits its value column. The round-one test output is an explicitly labelled exact-prefix excerpt: its appended code/value inventory is excluded; the original full-file hash is retained. Other frozen records remain unchanged. If Andrew permits the used values to be included, a minimal used-value table and a self-contained reproduction could be added in a later reviewed change; no such decision is made here. No images included. No reading_review recorded.

AI agents did this work; no person has checked it.
