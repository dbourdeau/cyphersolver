# Marshal Biron to Henri IV, camp de Beauchamp, 1 June 1592 (BnF Dupuy 582 f. 69)

Status: in progress

## Source

- BnF, Dupuy 582, f. 69r-v (Gallica ark `btv1b100339308`, views 72-73). Original letter of Armand de Gontaut,
  baron de Biron, marshal of France, to the king, dated at Beauchamp, June 1592, signed "Biron". Dorez's
  catalogue of the Dupuy collection gives "camp de Beauchamp, 1er juin 1592, orig." (f. 69).
- Found 28 Dec 2026 from the machine-text cipher flags of the Voynich provenance session (second list of BnF
  volumes): the machine read the figures as letters (o for 0, i for 1). See
  `research/voynich_byproducts_2026-12-27/README.md`.
- A clear opening of about eight lines (on a despatch of M. de Sancy, and "Mais la multitude et qualite des affaires
  m'a permis plus de brefvete"), then about 38 lines of figures on f. 69r and about 30 on f. 69v, then a clear close and
  the signature. No decipherment on either page. View 74 was not fetched.

## The cipher and its key

The figures are the 1592 "chiffre commun" that Desenclos and Lasry identified (HistoCrypt 2024) when they read Henri
IV's letter to the Duke of Nevers of 12 Sept 1592 (fr. 3620 ff. 70-71). Its key is among Nevers's keys in BnF
fr. 3995, f. 140v (Gallica `btv1b525085665`, view 270). The table is transcribed in `key.md`: ten two-figure
numbers for each vowel (a 90-99, e 70-79, i 50-59, o 30-39, u 20-29), three numbers for each consonant (b 40 41 46,
c 42 43 47 ... p 100-102 ... t 112-114, z 117 120), breved numbers 1-26 for doubled letters, nulls 121 and up, and
marked numbers for persons, towns and provinces. The figures are written run together; a group starting with 1 and
followed by two figures is a three-figure number.

`decipher.py` applies the table. The first three lines, read roughly from the 1500-px image
(`figures_rough.txt`), give "surtout je n'ay peu [m]oins faire que de representer a vostre [M]aieste le besoing de
son brief retour en ceste ...". So the key fits.

## Prior art

- Not in the project's ledgers or in `catalogue.json` (28 Dec 2026).
- Tomokiyo, "Early French figure ciphers" (cryptiana, July 2024), summarising Desenclos and Lasry: Biron used the
  cipher in two letters of 1591. This 1592 letter is not mentioned there. The paper itself could not be read: its
  server (dspace.ut.ee) timed out on 28 Dec 2026, and the HistoCrypt links found lead to other Lasry papers.
- Biron's letters were edited by S. H. Ehrman and J. W. Thompson, *The Letters and Documents of Armand de Gontaut,
  Baron de Biron* (1936). That edition is not online and was not checked: it may print this letter, and perhaps the
  cipher passage deciphered. This must be checked before any claim that the passage is read here first.

## Remaining gaps

- the figures of f. 69r lines 4-38 and f. 69v (about 1,700 numbers) - workable: key in hand; needs sharp region
  crops of views 72-73 (BnF refused again on 28 Dec at 14:02, so they were deferred to a later session).
- whether Ehrman and Thompson (1936) printed the deciphered passage - not checked (edition not online).

## Escalation

- key: found and fitted (fr. 3995 f. 140v).
- images: plan for the next session, about 28 region crops (two halves, about 21% wide, by 9% high bands, from
  y 25% to 83% of each view), at least five minutes apart, stopping at the first refusal.
- then: two separate transcriptions of the figures, `decipher.py`, a language-model check for misread figures, and
  the name codes from the sharp key image.
