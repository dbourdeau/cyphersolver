# oxfords1921 - readings (English), British Army messages, Co. Tipperary, 11 and 14 December 1921

Each word comes out of `key.txt` (the Playfair square HALCYON) on `transcription.txt` pair by pair. Word division and
punctuation are ours. Letters in [ ] are not what the key gives: each bracket replaces one decrypted pair that a single
wrong cipher letter in the copy (or in the enciphering) would explain, and is read from the sense (NOTES.md lists the
cipher letter each needs). "Kilenfaule" is printed as it decrypts; it is Killenaule, the village the message was sent to.

## O1, 11 Dec 1921, O/C Oxfords, Tipperary, to O/C Oxfords, Killenaule

Ref today's Irish papers stop. Report re[be]ls in Kilenfaule area [wh]o are li[ke]ly to back up de Valera.

## O2, 14 Dec 1921, Oxfordshires, Tipperary, to O/C Troops, Killenaule

Do yo[ug]et leave from owners to manoeuvre over fields?

## O4, "From Brig. Tipp" to Troops, Cahir (December 1921, between the 15th and 17th)

All [... 2] held at seventy two hrs notice to move to Eng[la]nd [..]

## W2, Troops, Mullinahone, 5 February 1921, 7.5 p.m.

Cave search [... 3]. Watch Private Smith [..] nu[mb]er one Coy [..] he giving away informat[io]nz [..]

## Readings as compared by replay.py

<!-- replay O1 -->
Ref todays Irish papers stop report re[be]ls in Kilenfaule area [wh]o are li[ke]ly to back up de Valera
<!-- /replay -->
<!-- replay O2 -->
Do yo[ug]et leave from owners to manoeuvre over fields
<!-- /replay -->
<!-- replay O4 -->
All [..] [..] held at seventy two hrs notice to move to Eng[la]nd [..]
<!-- /replay -->
<!-- replay W2 -->
Cave search [..] [..] [..] watch private Smith [..] nu[mb]er one Coy [..] he giving away informat[io]nz [..]
<!-- /replay -->

## In modern English

O1: With reference to today's Irish papers: report the re[be]ls in the Killenaule area [wh]o are li[ke]ly to back up de Valera.
O2: Do yo[u g]et leave from the owners to manoeuvre over their fields?
O4: All [... 2] held at seventy-two hours' notice to move to Eng[la]nd [..]
W2: Cave search [... 3]. Watch Private Smith [..], nu[mb]er one Company. [Is] he giving away informat[io]n? [..]

Letters in [ ] are restored from the sense, as in the readings above; the modern English keeps the marks.

## Notes on the readings

- O1: 18 words; 15 come out of the key unchanged, counting Kilenfaule (the encipherer's spelling of Killenaule) as
  read; 3 need one pair each from the sense (rebels, who, likely).
- O2: 10 words ("you get" written yo[ug]et); 8 come out of the key unchanged; "you" and "get" share the one pair
  restored from the sense (2 holes). replay.py counts yo[ug]et as one token, so its word count is one lower than this count. The last cipher letter (Z) has no partner and is left out.
- De Valera's statement against the Treaty of 6 Dec 1921 appeared in the papers of 9 Dec 1921; the context is ours.
- O4: 14 words; 10 come out of `key_O4.txt` unchanged (all, held, at, seventy, two, hrs, notice, to, move, to); 4 are holes:
  the nine letters after "all" (ramrunist, two words at least; an independent reader suggested "R.A.M.C. units" with two
  slips, not counted), England (its pair holds the letter lost in the four-letter group BWNG; only a T in the fifth place
  gives "la", NOTES.md) and the closing letters (rm, d). Read share 10/14 = 0.714.
- W2: 18 words; 10 come out of `key_W2.txt` unchanged (cave, search, watch, private, Smith, one, Coy, he, giving, away);
  8 are holes: the rest of the first part after "search" (elaeydxk ... uckz, at least three words, sized as an estimate),
  the f after Smith (an initial perhaps; not counted), number (the copy has FF, which Playfair cannot produce; HF would
  give mb), the pair after Coy (a letter lost at the gap in "L LBH"; if that letter was R the pair is "is", the only reading suggested here, marked [Is] in the modern English and still a hole), information (its pair holds the letter lost at the gap
  in "CQL T"; the z after it is the key's letter, left as it stands) and the closing letters (xtsz). Read share 10/18 = 0.556.
- "Coy" is the Army's abbreviation for company. Private Smith and the company are not identified.
