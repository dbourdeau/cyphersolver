# Qalamos sweep via the K10plus route (26 Nov 2026)

Qalamos (`qalamos.net`) and Orient-Digital refuse the connection from this network, in curl and in Chrome (as in the
15-21 Nov waves). Route used instead: K10plus SRU (`sru.k10plus.de/opac-de-1`, picaxml), which holds the Berlin
Staatsbibliothek records that Qalamos displays (field `006X` = `QAL`, platform `220B` = "IIIE Orient-Digital").

## What was done

- 20 cipher terms (German, English, Arabic script) in `pica.xall`, filtered to Arabic-script / Orient-Digital records
  (`k10.py`): only 11 records, none a manuscript cipher (Maimonides, Ottoman ferman books, a mu'amma treatise print).
- Enumerated the whole set `pica.xall="Islamische Handschriften digital"`: **8,917 records** (7,682 with a Qalamos id),
  all Berlin SBB-PK (`k10_enum.py`, 50 per request, about 6 min). Grepped every field for cryptology vocabulary
  (muʿammā, taʿmiya, rumūz, kunūz, ḥurūf, awfāq, istiḫrāǧ, ṭilasm, geheim, Chiffre, Kryptogr...): 36 hits.

## Result

**No ciphertext candidate found, and none can be found this way.** The Qalamos records in K10plus are
"Rumpfkatalogisat als Dummy" (field 047A): title, author, date, shelfmark, folio range and the digitisation flag, with no
description. A cipher passage inside a manuscript is not named in them, so a keyword search cannot see it. The 36 hits are
titles only, and all are treatises or Sufi/occult texts, not enciphered text:

- Cryptology-adjacent treatises: *Ḥall ar-rumūz wa-kašf mafātīḥ al-kunūz* (Wetzstein II 1109, 1757; Sprenger 845, 1364;
  Opp. or. 317), *Rumūz al-kunūz* (Wetzstein II 1282, 1340), *Rumūzü'l-künūz* (Ms. or. quart. 15), *Lauḥ aḏ-ḏahab min kitāb
  al-ḥurūf* (al-Būnī, Ms. or. oct. 3928 ff. 86r-99v), *Maʿānī asrār al-ḥurūf* (Ms. or. fol. 80, 1270), *Muʿammayāt*
  (Petermann I 685), muʿammā riddle items (Sprenger 1641, Ms. or. fol. 4088). Riddle poems and letter-magic, not cipher.
- Two "Sammelhandschrift" hits (Minutoli 187, 835 ff.; Ms. or. quart. 146, 692 ff.) have no description in K10plus.

Wetzstein II 203 (lead 2887) is confirmed digitised (PPN 1982423900, 145 ff., c. 1675), shelfmark only; still unopened.
Ms. or. oct. 3629 and Ms. or. oct. 1474 (earlier leads) did not turn up in this set by title.

## What would still work

- A network that reaches `qalamos.net`, then the cipher leads from `sweep_2026-11-15_arabic/part_B.md` (Wetzstein II 203,
  Ms. or. oct. 3629 ff. 1a/72b, Ms. or. oct. 1474 f. 1a).
- Qalamos full-text search is the only index that sees descriptions where Berlin has written them (the fully catalogued
  records, not these dummies); K10plus does not carry those texts.
