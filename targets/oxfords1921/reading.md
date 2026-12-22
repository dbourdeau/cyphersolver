# oxfords1921 - readings (English), British Army messages, Co. Tipperary, 11 and 14 December 1921

Each word comes out of `key.txt` (the Playfair square HALCYON) on `transcription.txt` pair by pair. Word division and
punctuation are ours. Letters in [ ] are not what the key gives: each bracket replaces one decrypted pair that a single
wrong cipher letter in the copy (or in the enciphering) would explain, and is read from the sense (NOTES.md lists the
cipher letter each needs). "Kilenfaule" is printed as it decrypts; it is Killenaule, the village the message was sent to.

## O1, 11 Dec 1921, O/C Oxfords, Tipperary, to O/C Oxfords, Killenaule

Ref today's Irish papers stop. Report re[be]ls in Kilenfaule area [wh]o are li[ke]ly to back up de Valera.

## O2, 14 Dec 1921, Oxfordshires, Tipperary, to O/C Troops, Killenaule

Do yo[ug]et leave from owners to manoeuvre over fields?

## Readings as compared by replay.py

<!-- replay O1 -->
Ref todays Irish papers stop report re[be]ls in Kilenfaule area [wh]o are li[ke]ly to back up de Valera
<!-- /replay -->
<!-- replay O2 -->
Do yo[ug]et leave from owners to manoeuvre over fields
<!-- /replay -->

## In modern English

O1: With reference to today's Irish papers: report the re[be]ls in the Killenaule area [wh]o are li[ke]ly to back up de Valera.
O2: Do yo[u g]et leave from the owners to manoeuvre over their fields?

Letters in [ ] are restored from the sense, as in the readings above; the modern English keeps the marks.

## Notes on the readings

- O1: 18 words; 15 come out of the key unchanged, counting Kilenfaule (the encipherer's spelling of Killenaule) as
  read; 3 need one pair each from the sense (rebels, who, likely).
- O2: 10 words ("you get" written yo[ug]et); 8 come out of the key unchanged; "you" and "get" share the one pair
  restored from the sense (2 holes). replay.py counts yo[ug]et as one token, so it reports 27 words where this count has 28. The last cipher letter (Z) has no partner and is left out.
- De Valera's statement against the Treaty of 6 Dec 1921 appeared in the papers of 9 Dec 1921; the context is ours.
