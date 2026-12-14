# Jean X. Z. in Le Figaro, 2 September 1876

Status: in progress (read in part; 5 of 7 cipher groups are the key's output, under the 80% of the open-avenues tier, and two gaps are workable)

[Catalogue 5615](https://cyphersolver.com/solve/5615.html) · [Le Figaro at Gallica](https://gallica.bnf.fr/ark:/12148/cb34355551z/date18760902) · [Didier Müller's crop](https://www.apprendre-en-ligne.net/crypto/Figaro/1876/18760902-Jean.jpg) · [Müller's crop of DIX PAUL, 7 Sep 1876](https://www.apprendre-en-ligne.net/crypto/Figaro/1876/18760907-DIX.jpg) · [Daniel Navarro Leiva's transcription](https://github.com/Dani-Navarr0/Ciphers/blob/7db9e9ec16bdc30110f2cb9e1fcc2b0c4000c996/Le%20Figaro%20Unsolved/Samedi%202.9.1876%20-%2018760902-Jean.md) · [Issue #2058](https://github.com/dbourdeau/cyphersolver/issues/2058)

## Reading

Printed heading, in clear: *Jean X. Z. rempla. acc. aigu par f grave par a.* (Jean X. Z., replace the acute accent by f, the grave by a).

Cipher: `Zaev 7q m46qn m646mvqvafv 7n 7nqfm 46qvaqscm5z.`

Proposed reading: Vous ai écrit [m]ercre[d]i. Sol[d]at a-t-il écri[t]? Soi[g]ne[z]-[vous].

I wrote to you [?on Wednesday]. Has the [?soldier] written? [?Take care of yourself.]

[Transcription](notices/5615/transcription.txt) · [Key](key.tsv) · [Literal output by group](notices/5615/decryption.tsv) · [French](notices/5615/reading.txt) · [English](notices/5615/english.txt)

Sure part: the first 11 body signs, *Zaev 7q m46qn*, read VOUS AI ECRIT with the DIX PAUL table and no exception. The rest needs four emendations and two signs for which the table gives nothing: M before sign 12 (the group starts at E), D for v at signs 17 and 22 (the table has v = S; the writer or the compositor may have set v where DIX has u), the T that would end ECRIT before the last group, and G for s (36) and Z for 5 (39), which make SOIGNEZ. The last V is read as the initial of *vous*. G and Z are conjecture. 2 Sep 1876 was a Saturday, so *mercredi* would be 30 Aug.

Context: Müller's reading of DIX PAUL (7 Sep, credited to Vijay) begins *Pas vous inquiéter. Soldat écrivant paraît rien savoir*, which speaks of a soldier writing, as the question here does; the identity of Jean, the soldier and the writer is unknown. The clear heading instructs the reader about accents; no accent occurs in the body.

## Key

Müller's table for DIX PAUL, as given in the issue (17 entries; [key.tsv](key.tsv)): z = V, a = O, e = U, v = S, 7 = A, q = I, m = E, n = T, 4 = C, 6 = R, f = L, c = N, u = D, i = Q, 3 = P; 5 and o are marked unknown. Jean uses 14 distinct signs; 12 of them have a value in the table (s and 5 have none). The contributor's "38 of 40 positions" is the count of body signs with a value (the 40 less the one s and the one 5). The table was checked on 13 Dec 2026 against Müller's page for 7 Sep 1876 (17 entries, 5 and o marked unknown), which matches the contributor's file dix-paul.csv.

DIX PAUL has `zaev` (VOUS) and `m46qz7cn`; its word for SOLDAT is `vafu7n`, where this notice has `vafv 7n`: the same word with v at the fourth sign, which is why the contributor reads v as u at 17 and 22. With 40 signs a printer's slip is likely, not proved.

## How the key was obtained

An existing key, newly matched to this document: Müller's DIX PAUL table, credited by his index to Vijay (v). The contributor (Anxo, @jgs, with OpenAI Codex) compared the groups with the DIX PAUL crop on 12 Dec 2026 and proposed the reading. The reading of this notice was not published before; Müller's index of 2 Sep 1876 lists no reading (seen 13 Dec 2026), and the contributor says he sent Müller the proposal on 12 Dec. The table and its DIX reading were published earlier by Müller.

## Transcription doubts

- v (signs 17 and 22) - read: v; checked: image, decode, transcription; the key gives S, the sense wants D, and DIX prints u in the same word (vafu7n). The sign is kept as printed and the D is a marked emendation. Navarro Leiva's transcription (as linked in the issue) was not re-read for these two signs.
- 5 (sign 39) - read: 5; checked: image, decode; marked unknown in Müller's table, kept as printed.

## Remaining gaps

- s (36) and 5 (39) have no value in the table; G and Z are conjecture. Blocker: workable (other notices in the same system could give them).
- M of MERCREDI and the T of ECRIT are not printed. Blocker: needs-physical-access (the crop is cut from the Gallica scan; only another exemplar shows whether the print omits them).
- v read as D at 17 and 22. Blocker: too-short (40 signs cannot show whether it is a slip).

## Escalation

- [x] siblings. DIX PAUL, 7 Sep 1876, compared (table and reading). Other notices of the same system were not searched.
- [ ] known-keys. Müller's tables for other 1876 notices and the Navarro Leiva list of unsolved notices to be searched for s and 5.
- [ ] print. Not searched beyond Müller's index; Figaro notices have no printed editions.
- [ ] key-rebuild. Not tried: with 40 signs there is little to rebuild; the cheap step is a sibling that uses s or 5.
- [ ] retry. After a sibling gives s or 5, retry the last group.
- [n/a] clear-pages. The heading is the only clear text.

## Reproduction

From the repository root run

~~~
python3 targets/figaro1876jean/replay.py
python3 docs/_replay.py figaro1876jean --check
python3 docs/_check_reading.py figaro1876jean
~~~

Double brackets in the transcription mark cipher groups; the printed heading is outside them and outside the replay. `docs/_replay.py` reports 5 of 7 cipher groups as the key's output and the other two as marked emendations; by signs, 36 of 40 are the key's output and unmarked. Replay marks `[vous]` whole for the final V so that its alignment counts it as one expansion.

The contributor used OpenAI Codex (GPT-6) for research, crop review, Python checks, translation and drafting, and asked that the credit read Anxo (@jgs). The review (an AI agent for the maintainers) compared the transcription with both crops, decoded by hand and by replay; no human sign check is claimed. Source gallica.bnf.fr / Bibliothèque nationale de France; Didier Müller's public crops are linked only.
