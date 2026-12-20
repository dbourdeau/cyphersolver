# Mirabeau's Berlin despatch X, 12 August [1786] (catalogue 717)

Status: attempted, open.
Outcome: not solved; 0 of 43 cipher groups has a confirmed value. The checked transcription and the correction from 42 to 43 groups are the contributions.

## Document

Honoré-Gabriel Riqueti, comte de Mirabeau, probably to the abbé de Périgord (Talleyrand), during Mirabeau's secret Berlin mission for Calonne. Archives diplomatiques (La Courneuve), Mémoires et documents, France, 53MD/1884, f. 29r (old foliation 51). The clear heading is “X. en reponse au no 3. le 12 aout.” The year 1786 is supported by the surrounding correspondence and the printed letter XII of 12 August 1786; the exhibition caption's 12 April 1787 conflicts with the visible month.

The MEAE exhibition facsimile is the only manuscript image obtained:

- https://bibliotheque-numerique.diplomatie.gouv.fr/meae/fr/content/art-du-chiffre
- https://bibliotheque-numerique.diplomatie.gouv.fr/meae/sites/default/files/2025-06/FIG.6_53MD_1884_2000px_0.jpg
- Image SHA-256: `76edc4be2c0a9c0c11347cae97d74a3e9378fcd7c861dda8e7d592c6077d0a48`.

The public exhibition image was analysed and linked, not committed. No separately ordered reproduction or additional reuse conditions were supplied.

The archive record is https://archivesdiplomatiques.diplomatie.gouv.fr/ark:/14366/z4hm036br5xt . It describes 53MD/1884 as a 230-folio volume of originals, minutes and copies, including the secret Berlin correspondence and decipherments of five letters from Périgord to Mirabeau. It provides an inventory PDF but no page scans.

Dating and archive concordance (fauxnatty, issue #2831, 19 Dec 2026). The exhibition's 12 April 1787 is excluded by Mirabeau's itinerary: he left Berlin on 19 January 1787 and was at Tongres and Liège on 12-14 April 1787. The numbering "X" fits the Rheinsberg visit (as in the printed letter of 12 August 1786), so the favoured date is 12 August [1786]; Welschinger's 22 August for letter XII is probably a misprint. Concordance: former Prusse 16 = France 1884 = 53MD/1884; Prusse 40MD/14 (former Prusse 15) is a separate modern copy, microfilm 8609 (Prusse inventory p. 5 n. 1). The itinerary sources cited in the issue (Welschinger pp. 491, 493; *Lettres ... à un de ses amis*; Harsin 1954; *Histoire secrète* I p. 43) and the inventory note were not opened in the round 18 review (20 Dec 2026); the month on the leaf itself ("12 aout") was checked on the facsimile.

## Prior work

Camille Desenclos and Clinet, *Art du chiffre* (MEAE, 2025), exhibit the page as undeciphered. Satoshi Tomokiyo, “Mirabeau's undecoded letter (1787?)”, 14 July 2026, transcribed the same 43 groups and reported no decipherment: https://cryptiana.blogspot.com/2026/07/mirabeaus-undecoded-letter-1787.html . Searches on the shelfmark, correspondents, dates and distinctive groups found no later reading or DECODE key.

Two printed witnesses were checked as external-plaintext candidates:

1. *Histoire secrète de la cour de Berlin* (1789), vol. 1, letter XII, p. 74, dated 12 August 1786: https://archive.org/details/bim_eighteenth-century_histoire-secrete-de-la-c_mirabeau-gabriel-honor_1789_1/page/n91/mode/1up .
2. Henri Welschinger, *La Mission secrète de Mirabeau à Berlin* (1900), letter XII, p. 161, dated **22** August 1786: https://archive.org/details/lamissionsecrt00welsuoft/page/n170/mode/1up . Welschinger modernises the text and adds “mon cher maître”. His footnote says that a cipher despatch followed this letter and remained untranslated. The printed clear letter therefore cannot be assumed to be a decipherment of the cipher page; it may be the preceding clear sibling.

## Transcription

`transcription.txt` contains the heading and eleven cipher lines. There are **43 groups, all distinct**, range 57–1450. Line 2 contains five groups; the other full lines contain four. This agrees exactly with Tomokiyo and corrects the catalogue note's count of 42. The four two-digit groups are 71 (position 5), 61 (position 8), 57 (position 9), and 99 (position 38). The other 39 groups are at least 426; there are no values from 100 through 425.

Enhancing and horizontally flipping the image did not make any faint show-through group reliably legible.

## System and tests

The visible system is a numeric diplomatic code. Its exact construction remains undetermined. A word-level nomenclator with homophones or a two-part arrangement is compatible with the evidence; a solver cannot infer a roughly 1,500-entry codebook from 43 singleton groups without external values.

`analyze.py` tokenises the two printed candidates, exhaustively tests strict one-part word-code alignments with arbitrary null placement, and runs a matched synthetic one-part control at the same length. Output is in `analysis.txt`.

- The 1789 candidate has 41 tokens when ampersands count as tokens, or 39 when the two ampersands are left unencoded. It repeats `a/à` three times, `une` twice, and `&` twice.
- The 1900 candidate has 45 tokens under the same tokenisation and does not match the cipher length even before repeated-token constraints.
- Neither candidate gives a consistent strict one-part alignment. The matched synthetic control does recover its key, so the negative test is functioning.
- A two-part or homophonic word code is not ruled out. Because every real cipher group occurs once, a one-letter candidate cannot independently verify the assignments.

### Exact but unverified 1789 alignment

A numerical coincidence gives one precise hypothesis. Excluding the two ampersands leaves 39 words in the 1789 letter, exactly the number of cipher groups of three or four digits. `alignment_1789_h2.tsv` aligns those 39 groups sequentially to those 39 words and treats 57, 61, 71 and 99 as nulls. Repeated plaintext words receive different numbers, as a homophonic code permits.

This is **not a recovered key or a reading**. The alignment was constructed from the candidate, and no repeated code, held-out passage, key sheet, or sibling decipherment tests it. It is saved so that f. 29v or another ciphertext can falsify or confirm it.

## Key and reading

No key value is confirmed. Nulls are unknown. No decipherment is asserted; the sure reading share is 0/43 cipher groups. The printed candidate texts are in `candidate_plaintexts.txt`, separate from the ciphertext transcription and hypothetical alignment.

## Remaining gaps

- All 43 values on f. 29r - blocker: no-key-material; 43 singleton groups are insufficient for ciphertext-only recovery of a large codebook.
- F. 29v and the neighbouring cipher leaves - blocker: needs-physical-access; only f. 29r is online.
- The five Périgord decipherments and any code table in 53MD/1884 - blocker: needs-physical-access; these are the best route to independent values.
- The relationship among manuscript despatch X, printed letter XII, and Welschinger's 22 August date - blocker: needs-physical-access; unresolved until the neighbouring leaves and 40MD/14 (microfilm 8609) can be compared.

## Escalation

Request f. 28–31 first, including both sides, then the five Périgord ciphertext/decipherment pairs and any tables in 53MD/1884. Test `alignment_1789_h2.tsv` against every new cipher occurrence before treating any of its values as evidence. Compare the numbering “X / réponse au n° 3” with 40MD/14 (microfilm 8609) and Welschinger's manuscript notes.

## Transcription doubts

- none: all 43 groups were read on the enlarged facsimile and agree with Tomokiyo's independent transcription. The count discrepancy was resolved by the five groups visible in line 2. Faint show-through was not transcribed.
