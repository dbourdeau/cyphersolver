# casimir1618 — reading and translation

Willem Lodewijk of Nassau, stadholder of Friesland, to an unnamed officer, Leeuwarden, 5 April 1594 (KHA A23-311,
scan 027). Key recovered from the ciphertext alone by William L. L. Williams V with Google Gemini (issue #2213);
`decryption.txt` is `replay.py` applying `key.json` to `cipher_027_v2.txt`, unchanged. Not yet checked against the
scan: the three marked words below need the full-size image.

## Reading (period Dutch with Low German forms; u/v and i/j normalised, word division supplied)

The clear text of the letter around each run is in «guillemets»; letters in `[ ]` are changes to the key's output
(see Doubts), so three bracketed words count as holes until the scan is checked. `[soldaten]` is not a change: the
word sign for *soldaat* written twice (S32 S32) is the plural, and it counts as read.

1. «dat ghij bis» den lezten Iunii u behelpen kont «welcken ons»
2. «dicwiel mes det» vochtigen we[d]ers halven dat velt nit so seer vroe sal konnen gebruiken «ock der heeren»
3. «ock der heeren» Staten kriegsvolck [voor] maio nit «verdick is»
4. «mij dat» deser soldaat ons bericht «als soldt»
5. «ghij etobaal» versterckung van [soldaten] «begeeren daervan»
6. «welcke wij seer» swaerlick solden weten [aver] te brengen «ende hebben»
7. «ditmael thelue» nit wagen derven «sonder»
8. «sonder» wtgestelt bis gi ons «beter antwoording»
9. «geeft» woe ende wes weges «dat ons andtwoordt»

## Translation

1. ... that you can make do until the last of June ...
2. ... because on account of the wet weather one will not be able to use the field so very early ...
3. ... also the Lords States' troops are not ready before May ...
4. ... [told] me that this soldier informs us ...
5. ... you desire reinforcement of soldiers ...
6. ... which we would with great difficulty know how to bring over ...
7. ... this time [have] not dared to risk it ...
8. ... put off until you give us a better answer ...
9. ... how and in what way ...

Summary: the recipient must hold out until the end of June; the wet spring keeps the field unusable and the States'
troops will not be ready before May; the reinforcement of soldiers he asks for would be hard to bring over, so it is
put off until he answers better. The letter falls in the run-up to the siege of Groningen (May–July 1594).

## Doubts (to check on the full-size scan)

- Run 2, `weaers`: the third sign is S21 (a); S01 (d) gives *weders* (des weders halven). S01/S21 is a look-alike
  pair already listed under Transcription doubts in NOTES.md.
- Run 3, `uooor`: three S16 in a row; one is probably a duplicate from the crop edge (a doubled pair was removed at
  a crop edge in run 2 before), giving *voor*.
- Run 6, `abur`: *aver* (over) is a conjecture from the sense. It needs two letters changed (b to v, that is S12, and
  u to e, that is S10), not one; run 6 position 24 (S12) was itself changed from S02 by `recheck_027.md`. Counted as a hole.

## Count

47 cipher words (the two word signs counted as words, S32 S32 as one). 44 read (soldaten from the doubled word sign
included); weders, voor and aver count as holes. 44 of 47 = 0.936: read in part. If the scan confirms the three readings, 47 of 47.
