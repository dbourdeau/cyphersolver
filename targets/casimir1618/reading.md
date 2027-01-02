# casimir1618 — reading and translation

Willem Lodewijk of Nassau, stadholder of Friesland, to an unnamed officer, Leeuwarden, 5 April 1594 (KHA A23-311,
scan 027). Key recovered from the ciphertext alone by William L. L. Williams V with Google Gemini (issue #2213);
`decryption.txt` is `replay.py` applying `key.json` to `cipher_027_v3.txt`, unchanged. The three doubtful words were
checked on the scan on 14 Dec 2026 by a blind human check (see Doubts); four signs of the transcription were corrected.

The clear words around the runs were read again on scan 027 on 27 December 2026 (AI agent, for the maintainers; issue
#4443) and corrected here: *welckes, diewiel men des, etwas, begeren, tselue, anwisung*. `cipher_027_v3.txt` and
`decryption.txt` keep the older clear words in their brackets; the cipher signs are not touched.

## Reading (period Dutch with Low German forms; u/v and i/j normalised, word division supplied)

The clear text of the letter around each run is in «guillemets»; letters in `[ ]` are changes to the key's output
(see Doubts), so three bracketed words count as holes until the scan is checked. `[soldaten]` is not a change: the
word sign for *soldaat* written twice (S32 S32) is the plural, and it counts as read.

1. «dat ghij bis» den lesten Iunii u behelpen kont «welckes ons»
2. «diewiel men des» vochtigen weders halven dat velt nit so seer vroe sal konnen gebruiken «ock der heeren»
3. «ock der heeren» Staten kriegsvolck voor maio nit «verdick is»
4. «mij dat» deser soldaat ons bericht «als soldt»
5. «ghij etwas» versterckung van [soldaten] «begeren, daervan»
6. «welcke wij seer» swaerlick solden weten deur te brengen «ende hebben»
7. «ditmael tselue» nit wagen derven «sonder»
8. «sonder» wtgestelt bis gi ons «beter anwisung»
9. «geeft» woe ende wes weges «. Wt u andtwoordt»

## Translation

1. ... that you can make do until the last of June ...
2. ... because on account of the wet weather one will not be able to use the field so very early ...
3. ... also the Lords States' troops are not ready before May ...
4. [It surprises] me that this soldier informs us ...
5. ... as if you wanted some reinforcement of soldiers, [of which your letter says nothing] ...
6. ... which we would with great difficulty know how to get through ...
7. ... this time [have] not dared to risk it ...
8. ... put off until you give us better directions ...
9. ... how and in what way ...

Summary: the recipient must hold out until the end of June; the wet spring keeps the field unusable and the States'
troops will not be ready before May; the reinforcement of soldiers that a soldier says he wants (his own
letter does not mention it) would be hard to bring over, so it is put off until he gives better directions. The letter falls in the run-up to the siege of Groningen (May–July 1594).

## Doubts (settled on the scan, 14 Dec 2026)

One reader, without seeing the expected answers, compared each doubtful sign on the scan with two example signs from the
same page (and counted the signs in run 3); three control signs came out as expected. Answers and the key written before
them: `williams_blindcheck_20261214/`.

- Run 2, `weaers`: the third sign matches S01 (d), not S21: *weders* (des weders halven).
- Run 3, `uooor`: two S16, not three: *voor*.
- Run 6, `abur`: the first sign matches S01 (d), not S21, and the second S02 (e), not S12 (the change made by
  `recheck_027.md` is reverted): S01 S02 S10 S22 = *deur*, the period form of *door* (through): *swaerlick solden weten
  deur te brengen*, would hardly know how to get [them] through. This replaces the conjecture *aver*.

## Count

47 cipher words (the two word signs counted as words, S32 S32 as one). All 47 read as the key gives them on
`cipher_027_v3.txt`: 47 of 47 = 1.0. Before the scan check: 44 of 47 = 0.936.
