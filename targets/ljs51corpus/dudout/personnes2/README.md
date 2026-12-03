# Penn LJS 51 — people in the compiler's headings, second pass (dudout)

Follow-up to PR #1050 (first pass). Same heading readings (frozen in the first pass, SHA-256
`ffa417d72ee883c5ebb43d131897d3a4c87da7216b3ac98f606333a56d0d6a2b`; all twelve headings confirmed by Daniel on the masters).
Criterion fixed before this pass (local SHA-256 `72ee503b9f36c9085646813e70f0e4052c4623f4e656e9716b07a7ff06f0eabf`, 2026-11-28T21:44:02Z):
"sure" = at least 3 independent concordant elements (ism, laqab, nasab, nisba, office, place, date), none contrary, **and at least one
pre-modern source**; a modern summary alone caps at "probable"; "probable" = 2 elements; "not found" = fewer, or homonyms not resolved.
No statistical measurement, so no holdout freeze (#1023) is needed.

Images: University of Pennsylvania, LJS 51, OPenn (public domain). No new images were used in this pass.

## New sources (OpenITI)
- al-Ḥusaynī (d. 765), *Dhayl al-ʿIbar* (741-764): `0765AbuMahasinHusayni.DhaylCibar.ShamAY0034590BK2-ara1`,
  https://raw.githubusercontent.com/OpenITI/0775AH/master/data/0765AbuMahasinHusayni/0765AbuMahasinHusayni.DhaylCibar/0765AbuMahasinHusayni.DhaylCibar.ShamAY0034590BK2-ara1
- al-Ḥusaynī, *Dhayl Tadhkirat al-ḥuffāẓ*: `0765AbuMahasinHusayni.DhaylTadhkira.Shamela0007307-ara1.completed` (same repository)
- Ibn Ḥijjī (d. 816), *Taʾrīkh* (769-815): `0816IbnHijji.Tarikh.Sham19Y0019065-ara1`, https://raw.githubusercontent.com/OpenITI/0825AH/master/data/0816IbnHijji/0816IbnHijji.Tarikh/0816IbnHijji.Tarikh.Sham19Y0019065-ara1
- Ibn Ḥabīb, *Tadhkirat al-nabīh*: not in OpenITI (the 0800AH repository has only his *Muqtafā* and *Nasīm al-ṣabā*). Not consulted.
- Ibn Kathīr, *al-Bidāya*, re-read for the years 760-762 (same file as in PR #1050).
Page numbers are OpenITI markers (VxxPyyy) of the Shamela editions; they should be checked against print before citation.

## Results
| Heading | First pass (#1050) | This pass |
|---|---|---|
| 99r.8, Taqī al-Dīn Ibn Murājil | sure; date of his Alexandria post not found | sure; **Alexandria post dated 760/761** (below) |
| 86r.7, Shaykh Dāwūd, pupil of Tāj al-Dīn Ibn ʿAṭāʾ | sure (website summary) | **probable** — no pre-modern notice found (your point 5) |
| 37v.10, 38v.8, Badr al-Dīn al-Jawlānī | not found | not found |
| 100r.6, Tāj al-Dīn Ibn al-Malīḥ | not found | not found |
| 102v.6, Tāj al-Dīn, nāẓir of Qaṭyā | not found | not found (one nāẓir of Qaṭyā in 762 is Fakhr al-Dīn: excluded) |
| 22v.8, 24v.4, 85v.6, 105v.5, 1r.1 | not found | not found |

### Ibn Murājil and Alexandria (99r: «عند دخولنا اسكندرية المحروسة»)
*Dhayl al-ʿIbar*, V06P332-333, in the section for 761:
«ولى القاضى جمال الدين أحمد بن الرهاوى نظر الجامع الأموى عوضا عن الصاحب تقى الدين ابن مراجل بحكم إقامته على نظر الإسكندرية ثم قدم فى العشر الأخر من ربيع الأول على وظيفته نظر الجامع على عادته وصرف ابن الرهاوى»
— Ibn al-Rahāwī was given the supervision of the Umayyad Mosque in place of Ibn Murājil "because he was residing in the supervision
(naẓar) of Alexandria"; Ibn Murājil came back in the last ten days of Rabīʿ I and took his post again.
- Year: the passage stands after the heading «سنة إحدى وستين وسبعمائة» (which follows the death of Jamāl al-Dīn Ibrāhīm, Dhu l-Ḥijja 760)
  and before the obituaries of 761 (Khalīl al-ʿAlāʾī, Muḥarram 761; Ibn Hishām, Dhu l-Qaʿda 761). Neighbouring events (Baydamur's Sīs
  campaign, Jumādā II; arrest of Asandamur and Baydamur's appointment to Damascus, Shaʿbān) are dated 761 by Ibn Kathīr.
- Caveat: the item opens with «وفى صفر» but stands after Jumādā I-II items; the year is secure, the month (Ṣafar to Rabīʿ I) probable.
- Ibn Ḥajar, *Durar* no. 1857: «ونظر الاسكندرية مرة» ("the supervision of Alexandria once"). No other mention of Ibn Murājil at Alexandria
  in *Sulūk*, *Bidāya*, Ibn Rāfiʿ, *Aʿyān* or *Nujūm*.

**Dating.** Ibn Murājil held Alexandria around late 760 until Rabīʿ I 761 at the latest (start not found). If that was his only term,
the compiler's arrival at Alexandria in 99r falls c. 760-761, in his second Egyptian period (end of 759/760-762,
`identity_ibn_durayhim.md`). This is **probable** (one source; month uncertain). It puts 99r near 101v.2-102r.1 (749-761, PR #1050).

### Dāwūd al-Shādhilī (86r)
Searches for «باخلا|ماخلا|داود بن عمر بن إبراهيم» in fourteen OpenITI texts found no notice. The identification rests only on
https://tarajm.com/people/45757 (summarising Ibn al-Qāḍī, *Durrat al-ḥijāl*, and Makhlūf, *Shajarat al-nūr*), so it is **probable**.

### Searches that found nothing
- al-Jawlānī: in the three new texts only the region al-Jawlān (Ibn Ḥijjī V01P432). Ibn al-Malīḥ: «المليح» only as an adjective
  («بخطه المليح») or the Malīḥa madrasa.
- Qaṭyā: *Dhayl* V06P344 (762), «الصاحب فخر الدين ناظر قطيا» made nāẓir al-dawāwīn of Syria; laqab differs from 102v, excluded.
- New queries for the margin of 22v («غنم/غانم الخطيب»), sūq al-khayl (24v), and the other names gave nothing usable.

## Prior work
Daniel Bourdeau, `targets/ljs51corpus/identity_ibn_durayhim.md` and `identity_readings.md` (origin/main), and his review of PR #1050.
The Durar wording for Ibn Murājil was already quoted in that review. What this pass adds is the *Dhayl al-ʿIbar* passage and its date.
