# PO in Le Figaro, 23 October 1889

Status: in progress (read, 32 of 32 coded signs; the write-up page is still owed: it needs a cipher snip cut from Müller's crop and a claims review; two points are asked of the contributor, below)

[Catalogue 5884](https://cyphersolver.com/solve/5884.html) · [Le Figaro at Gallica](https://gallica.bnf.fr/ark:/12148/cb34355551z/date18891023) · [Didier Müller's crop](https://www.apprendre-en-ligne.net/crypto/Figaro/1889/18891023-PO.jpg) · [Müller's crop of POYA, 16 Oct 1889](https://www.apprendre-en-ligne.net/crypto/Figaro/1889/18891016-POYA.jpg) · [Daniel Navarro Leiva's transcription](https://github.com/Dani-Navarr0/Ciphers/blob/5b0481799d3f5b2713c0e5c915e9ca9d22126dad/Le%20Figaro%20Unsolved/Mercredi%2023.10.1889%20-%2018891023-PO.md) · [Issue #2053](https://github.com/dbourdeau/cyphersolver/issues/2053)

## Reading

Printed heading and signature, in clear: *Po.* and *B.* Cipher: `8 05m 450 t5813 8515q8 450 mzt 7fmo 85mo`.

Received your letters. Thank you. [I shall] receive a letter on Saturday, poste restante.

In French, with the abbreviations the cipher leaves: *R[eçu] tes let[tres]. Merci. Recevr[ai/as] let[tre] sam[edi] post[e] rest[ante].* (the reading file writes the bracket from the first doubtful letter, `le[ttres]`, `res[tante]`, so that the replay's alignment marks it)

[Transcription](notices/5884/transcription.txt) · [Key](key.tsv) · [Literal output by group](notices/5884/decryption.tsv) · [French](notices/5884/reading.txt) · [English](notices/5884/english.txt)

A short personal notice: the advertiser acknowledges letters and says a further letter is to be received on Saturday at the poste restante. The cipher writes abbreviations (R, let, recevr, sam, post, rest); the ends are the editor's expansions and are not in the cipher. The verb `recevr` could continue as *recevrai* or *recevras*, so the direction of the next letter is uncertain; the contributor reports that Müller prints it as *Recevr[as]*. The earlier notice of 16 Oct, signed B. as well, has the sequence 450 mzt tzo 7fmo 85mo, which gives LET SAM MAT POST REST; on 23 Oct the same four groups occur without tzo (MAT, perhaps *matin*), so "morning" is left out of the translation. The advertiser, the reader and the meaning of the headings PO and POYA are not known.

## Key

The notice is read with the table of another notice, POYA of 16 Oct 1889, which is credited in Didier Müller's index to Müller (dm): a simple substitution of letters and digits, 13 signs: `0=T 1=C 3=I 4=L 5=E 7=P 8=R f=O m=S o=T q=V t=M z=A` ([key.tsv](key.tsv), as given in the issue). Both the digit 0 and the lowercase o stand for T; no sign of the notice is left out or reassigned. All 32 coded signs have a value, and 13 of the table's 13 signs occur.

Check made here (the crop of POYA was opened): the groups 450, mzt, 7fmo and 85mo and the signature B. recur on 16 Oct, where 450 mzt tzo 7fmo 85mo read LET SAM MAT POST REST with the same table, which supports the choice of key independently of this reading. Müller's own table was **not** seen here: it is reproduced from the issue, whose contributor retrieved it again on 13 Dec 2026 from the index (the 16 Oct 1889 date, key tables enabled, row 18891016-POYA) and reports that the 13 entries used agree in both tables. A link to the exact page for citing is asked of the contributor (below).

## How the key was obtained

An existing key (Müller's POYA table), newly matched to this notice by Anxo (@jgs), 12 Dec 2026, with OpenAI Codex (GPT-6). The reading is the contributor's; the maintainer review of 13 Dec 2026 (an AI agent, not a person) re-applied the table to the 32 signs of Müller's crop (`python3 targets/figaro1889po/replay.py`; docs/_replay.py: 32 of 32 signs exact) and reproduced R TES LET MERCI RECEVR LET SAM POST REST. No cryptanalysis was done: the key was not found here and the 32 signs are too few for a test of it.

## Published before?

The key is Müller's (index entry POYA, 16 Oct 1889, credited to dm). The contributor reports on 13 Dec 2026 that Müller's index now credits the reading of 23 Oct 1889 to jgs; the maintainer review could not query the index (its form returned a generic list), so this was not seen here. Daniel Navarro Leiva's repository lists the notice as unsolved. Not checked: other PO notices, and other uses of the POYA key.

## Asked of the contributor

- Link the exact page or table of Müller's POYA entry (values 0, 1, 3, 4, 5, 7, 8, f, m, o, q, t, z) so that it can be cited; the contributor's reply of 13 Dec gives the requests, which this folder has not run.
- Whether Müller's index lists a reading for 23 Oct 1889 apart from the contributor's: reported as credited to jgs (above), not seen here.

## Transcription doubts

- 0 or o (first group `05m`, line 1) - read: digit 0; checked: image (crop of 23 Oct), decode; the table gives T for both 0 and o, so the output is the same either way.
- none otherwise: the contributor's transcription matched Müller's crop (Po. 8. 05m 450. t5813. 8515q8. 450. mzt. 7fmo. 85mo. B.) in the maintainer review of 13 Dec 2026 (the crop was opened there).

## Remaining gaps

- The continuation of `recevr` (recevrai or recevras) - blocker: too short; the cipher stops at RECEVR, the expansion is editorial. No sign is unread.

## Escalation

- [x] siblings. The POYA notice of 16 Oct 1889 (the key's source) was opened and shares four groups; other PO or POYA notices were not searched for here.
- [x] known-keys and print. Müller's index (credited to dm) is the key's source; Navarro Leiva's repository was checked for a reading (above).
- [n/a] clear-pages, key rebuild, retry. All 32 signs read with the existing key.

## Reproduction

~~~
python3 targets/figaro1889po/replay.py
python3 docs/_replay.py figaro1889po --check
python3 docs/_check_reading.py figaro1889po
~~~

Double brackets in the transcription mark the nine cipher groups; the heading and signature are outside them. The French restores accents and expands the abbreviations in brackets; the decryption keeps the literal key output.

The contributor used OpenAI Codex (GPT-6) for research, cryptanalysis, image review, programming, translation and drafting, and asked that the credit read Anxo (@jgs); "no independent review is claimed". The review that reproduced the reading was made by an AI agent for the maintainers; no human sign check is claimed. Source gallica.bnf.fr / Bibliothèque nationale de France; Didier Müller's public crops are linked only.

Crop SHA-256 and a stored copy of the crop: not held in this folder. No write-up page yet: it needs a cipher snip cut from the crop and the claims review.
