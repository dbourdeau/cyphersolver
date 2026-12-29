# Lead from issue #4887: Vatican, Barb. lat. 5713, f. 134r (20 November 1558), and what was looked at in Barb. lat. (29 Dec 2026)

Found by Bryce Adams (issue #4887, with Antigravity / Gemini; notes CC BY 4.0). Cardinal Antonio Trivulzio, papal legate in France, to Cardinal Carlo
Carafa, from Poissy: three lines of digits in a letter otherwise in clear.

## The key is in print

Aloys Meister, *Die Geheimschrift im Dienste der päpstlichen Kurie* (1906), prints the "Cifra con il cardinal Trivultio legato in Francia" on
[pp. 196-197](https://archive.org/details/diegeheimschrift00meis/page/n211/mode/1up) and again, for reading and for writing, on [pp. 285-286](https://archive.org/details/diegeheimschrift00meis/page/n301/mode/1up).
Its original is Vat. Arch., Conc. 133, f. 94. Found in the review of the issue; the digits were copied once by an AI model from the DigiVatLib image.

| Digits | Key | Text |
|---|---|---|
| 7 9 4 / 87 / 27 08 9 | p-a-re / che / na-sc-a | pare che nasca (an 8 before 87 is not explained) |
| 02 / 7 3 8 9 / 67 06 05 5 67 06 9 | la / p-o-c-a / in-te-li-g-en-ti-a | la poca intelligentia |
| 87 9 / 06 (dot on 0) / 16 (dot on 6) / 8 | tr-a / il card. di / Lorena / et | tra il cardinale di Lorena et ... |
| 69 87 3 / 8 / 9 49 2 49 00 | al-tr-o / et / m-an-da-an-do | altro et mandando |
| 85 5 4 04 9 | se-g-re-ta-m | segretam[...] |
| 3 9 5 01 / 8 / 05 06 4 | o-m-i-ni / et / le-te-re | omini et lettere |
| 69 87 5 | al-tr-i | altri |
| 67 06 67 6 4 | in-te-n-de-re | intendere (last word) |

1 and 2 are nulls (2 is also *da*). `test_key.py` (it needs the Italian corpora of `lang/`, which are not in the repository) counts the letters in long Italian words that the digits can give: 46 with the printed key, at most 14 in
500 trials with the values shuffled. **This is a test of the key, not a reading**: the left margin is blotted, about a third of the digits are doubtful or not
placed, and the name after "Lorena et" is under a blot (05 with a dot below would be the Constable, Montmorency; not proved). No person has checked it.

**Next:** open Lestocquoy, *Correspondance des nonces en France: Lenzi et Gualterio, légation du cardinal Trivultio* (Acta Nuntiaturae Gallicae 14, 1977) at
20 November 1558. If the passage is not printed there, it is a small target of its own. Other letters of this legation can be read with the same key.

## Barb. lat. volumes looked at by the finder

89 volumes of the four ranges are digitised. 26 were sampled (about 6 to 12 images each; 5713: 68 images), with this one cipher:
5701, 5708, 5713, 5717, 5721, 5723, 5724, 5726, 5744, 5781, 6024, 6099, 6207, 6260, 6261, 7196, 7213, 7252, 7428, 7789, 7962, 8725, 8806, 8979, 9290, 9746.
A sample of 8 images in 200 can miss a short passage: these volumes are sampled, not closed. The original letters (5701, 5708, 5717, 5721, 5723, 5724, 5726) deserve a full look.

Not looked at, 63: 5727-5738, 5752; 6037, 6077, 6157, 6189, 6217, 6218, 6223, 6224, 6226, 6235, 6237; 7198, 7205, 7206, 7211, 7220, 7223, 7234, 7289, 7412, 7461,
7587, 7801, 7817, 7863, 7943, 8015; 8759, 8783, 8927, 8928, 8951, 9192, 9231, 9271, 9289, 9291-9296, 9300, 9395, 9405, 9463, 9613, 9636, 9642, 9717.
