# targets/athen1915 (Part 2) — Raw Decodes, Cleaned German Readings, and English Translations

This file pairs the **unedited deterministic decode** of each of the seven remaining catalogued NARA RG 242 T1022 Roll 854 Athens telegrams (`athen1915-06` through `athen1915-12`, extending Part 1's `athen1915-01` through `athen1915-05`; exact output of `replay_athen1915_part2.py`) with a **cleaned German reading** and an **English translation**. Conventions:
- Plain words without brackets are exact published Mackensen Satzbuch lookups attributed to George Lasry's *WWI Cipher Repository* (https://ww1ciphers.com/chapter/satzbuch-mackensen) or cleartext tokens on the telegram tape. Note: of the 19 lines added to the published table across Part 2 (20 occurrences, plus `62714 = Bauer` from PR #3857), only `26960 = b603-69 Zukunft` is attested on that site from another telegram (Galatz, 8 December 2026); the other 18 newly published values (and `62714 = Bauer`) rest on Roll 854 only and are not independent checks. Already-exact `67427 = b277-74` was updated on that site from `genutzt` to `gesandt(e)` (independently attested in Galatz, 10 December 2026). See `NOTES_part2.md`.
- `<word>` denotes a `qe-`-prefixed letter-by-letter reciprocal involution token (*Tafel eins*, https://ww1ciphers.com/chapter/satzbuch-mackensen-letter-groups).
- `{sign}` denotes a 4-digit supplement grammatical sign (`0158 = 080-15`, `1518 = 081-51`).
- `[word?]` denotes an unpublished Mackensen line inferred from its exact Bukarest `page-line` alphabetical bracket and German context (`[open:...]` marks genuinely unresolved entries).
- `[slip:XXXXX=word]` marks a raw-ink single-digit clerk slip preserved unedited in `athen1915_part2_messages.tsv`.

---

## Primary NARA Roll 854 Scan Provenance (SHA-256)

| File | Frame | Date | Bytes | SHA-256 |
| --- | ---: | --- | ---: | --- |
| `T1022-0854-00280.tif` | 280 | 1915-11-03 | `35910478` | `196cee5ddaa82be2f907ffee461283c642dcf2dc180827213af71bceda95134d` |
| `T1022-0854-00281.tif` | 281 | 1915-11-03 | `35910478` | `3c3ed0be6c2d6a623d6ded667a72257a32e14ac3170d0f716349752ebfcd3659` |
| `T1022-0854-00410.tif` | 410 | 1915-11-29 | `35788750` | `30a2dafa0717d1fc6324767d69ac527975a030f7e1587a4388d79439746b9c2b` |
| `T1022-0854-00443.tif` | 443 | 1915-12-13 | `35788750` | `3c76bf5d2a9053d90ab408890986bb7162e421a3ea0cb663fe6557756baa900d` |
| `T1022-0854-00444.tif` | 444 | 1915-12-13 | `35910478` | `961224ba6aa57c7a26f28ac6d7cab64d8e5944b6266c37804cfc166d4298d5fe` |
| `T1022-0854-00445.tif` | 445 | 1915-12-13 | `35301830` | `2fb75f9529959e04ffff31e7b4abd50ee4e0e733f57df1917a21ca7a7bd46626` |
| `T1022-0854-00457.tif` | 457 | 1915-12-16 | `34814918` | `36cfdc227741c6160df79f13daa2a79264adf2c2279e1ff1babe20fa49b65fd5` |
| `T1022-0854-00477.tif` | 477 | 1915-12-30 | `33841086` | `e92a98ce3d1dc274362c56eab1159f2f8a56104f28fcac93fde3c59a66ac3f21` |
| `T1022-0854-00521.tif` | 521 | 1916-01-14 | `37371222` | `84b63ce7247ae2e6d82fcd887945fa79ded1b41e0e88a042b97beb8eab0b26b3` |
| `T1022-0854-00539.tif` | 539 | 1916-01-18 | `37249494` | `0b03d7a8abd2b85d30852835215864de1bfa03e699f3eee6e9a8d6bf795e182e` |

---

## 6. `athen1915-06` — 3 November 1915 (Roll 854, ff. 280–281, File B 20665)

**Header:** `++ berlin 3 b , 3. 11. 1915 = an admiralstab dezernat b 3. - bitte um weitergabe nachstehenden telegrammes an militaer attachee deutsche gesandtschaft -- athen .-- =`
**Coverage:** `52/55` (94.5%) exact 5-digit Mackensen + `2/2` 4-digit supplement signs (`0158 = 080-15`, `1518 = 081-51`) (`1` raw-ink clerk slip `47241 -> 67241 = Pass`, `2` unpublished lines `68336` and `56068`; `30637`, `54078` ×2 [`a785=b783 Lörrach`], `13419`, `76281`, `65357` added to the published table from Roll 854 f.280 only).

**Raw unedited decode:**
> Melde- Lörrach Draht zwei ten (ordinal) November Kolon (:) Süd/Süden 70 ist zuverlässig er Agent unserem Stelle(n) Komma (,) hat Reise Auftrag gemäss ausgesandt Angabe / angegeben n sind glaubwürdig Punkt (.) bitte sein Rückkehr nach Lörrach er möglich en Punkt (.) sein Name(n) ist Doktor `[open:Lo../Lu..?]` Österreicher aus `[Alexandria/Alexandrien?]` er Reise `{past participle (sign)}` auf `[slip:67241=Pass]` Wagen `{drop the last letter (sign)}` ner drahtet Schluss Berlin drei b n 508

**Cleaned German reading:**
> Melde[stelle] Lörrach Draht 2. November: Süd 70 ist zuverlässiger Agent unserer Stelle, hat Reise auftragsgemäß ausgesandt [ausgeführt], Angaben sind glaubwürdig. Bitte seine Rückkehr nach Lörrach ermöglichen. Sein Name ist Doktor `[open:Lo../Lu..?]`, Österreicher aus `[Alexandria/Alexandrien?]`; er gereist [reiste] auf `[Pass]` Wagener. Drahtet. Schluss Berlin 3 b Nr. 508.

**English translation:**
> Reporting [post] Lörrach wire of 2 November: "Süd 70" is a reliable agent of our office, undertook the journey in accordance with orders, and his statements are credible. Please facilitate his return to Lörrach. His name is Dr. `[open:Lo../Lu..?]`, an Austrian from `[Alexandria?]`; he traveled on a `[passport]` in the name of Wagener. Wire back. End. Berlin III b No. 508.

---

## 7. `athen1915-07` — 29 November 1915 (Roll 854, f. 410, File B 23084)

**Header:** `berlindreib .+ es wird ergebenst gebeten , nachstehendes telegramm weiter gelangen zu lassen : militaer - attache deutsche gesandtschaft athen :`
**Coverage:** `14/14` (100.0%) exact 5-digit Mackensen (`0` clerk slips, `0` unpublished lines, `0` involution tokens; `71916 = b165-19 erbeten` added to the published table from Roll 854 f.410 only).

**Raw unedited decode:**
> Telegramm Nr. 9 verstümmelt angekommen Punkt (.) Wiederholung wird erbeten Schluss drei b st n 564

**Cleaned German reading:**
> Telegramm Nr. 9 verstümmelt angekommen. Wiederholung wird erbeten. Schluss 3 b St. Nr. 564.

**English translation:**
> Telegram No. 9 arrived garbled. Repetition is requested. End. III b, St. No. 564.

---

## 8. `athen1915-08` — 13 December 1915 (Roll 854, ff. 443–445, File B 24300)

**Header:** `+ berlindreibe 13/12 1915 = an adm . dezernat b 3 = mit der bitte um weitergabe - militaerattachee deutsche gesandtschaft athen =`
**Coverage:** `81/82` (98.8%) exact 5-digit Mackensen + `4/4` `qe-` letter involution (`1` raw-ink clerk slip `68811 -> 68841 = Pass-`, `0` unpublished lines; 5 lines added to the published table from Roll 854 f.443 only; already-exact `67427 = b277-74` updated from `genutzt` to `gesandt(e)`, attested in Galatz telegram `paaa-rz201-20053-img030-sb-mackensen`).

**Raw unedited decode:**
> Agent Nr. 2 der Nachricht(en) Stelle(n) `[slip:68841=Pass-]` Quelle unverzüglich Komma (,) `<ino>` `<nahama>` Komma (,) ist bereit s von Pass- Quelle unverzüglich auf Schiff und in Italien als Spion a gen drop the last letter (sign) verdächtig behandelt Komma (,) meldet aus Schweiz Komma (,) dass in Räume(n) der Gesandtschaft oder unter im Nachrichtendienst Bescheid Verrat er sein müssen drop the last letter (sign) Komma (,) da nur so Italien von seinen / seiner sendung Kenntnis haben könnte Komma (,) `<nahama>` wird zu Nachrichtenoffizier / Nachrichten- Berlin beordert und dann voraussichtlich Major `<friderici>` Nachrichtenoffizier / Nachrichten- Sofia zu gesandt(e) drop the last letter (sign) werden Schluss Nachrichtenoffizier / Nachrichten- Berlin Nr. ro / rö mi sch 6 7746

**Cleaned German reading:**
> Agent Nr. 2 der Nachrichtenstelle `[Pass-]`Quelle unverzüglich, Ino Nahama, ist bereits von Paß-Quelle unverzüglich auf Schiff und in Italien als Spionageverdächtig behandelt [worden], meldet aus [der] Schweiz, dass in Räumen der Gesandtschaft oder unter im Nachrichtendienst Bescheid [Wissenden] ein Verräter sein müsse, da nur so Italien von seiner Sendung Kenntnis haben könnte. Nahama wird zu Nachrichtenoffizier Berlin beordert und dann voraussichtlich Major Friderici, Nachrichtenoffizier Sofia, zugesandt werden. Schluss Nachrichtenoffizier Berlin Nr. römisch 6 7746.

**English translation:**
> Agent No. 2 of Intelligence Station `[Pass-]`Quelle urgent, Ino Nahama, was already treated as a suspected spy on board ship from Pass-Quelle urgent and in Italy; he reports from Switzerland that there must be a traitor within the premises of the Legation or among those knowledgeable in the intelligence service, as that is the only way Italy could have had knowledge of his mission. Nahama is being ordered to the Intelligence Officer Berlin and will then probably be sent to Major Friderici, Intelligence Officer Sofia. End. Intelligence Officer Berlin No. Roman VI 7746.

---

## 9. `athen1915-09` — 16 December 1915 (Roll 854, f. 457, File B 24528)

**Header:** `+ berlindreibe 16/12 = an admiralstab dezernat b 3 mit der bitte um weitergabe = militaerattachee deutsche gesandtschaft athen =`
**Coverage:** `16/16` (100.0%) exact 5-digit Mackensen + `1/1` `qe-` letter involution (`0` clerk slips, `0` unpublished lines — **complete reading**).

**Raw unedited decode:**
> für Nachrichtenoffizier / Nachrichten- Berlin ist Telegramm Adresse Kolon (:) Kraft in ob Berlin Schluss Nachrichtenoffizier / Nachrichten- Berlin Nr. `<roemisch>` 6 7846

**Cleaned German reading:**
> Für Nachrichtenoffizier Berlin ist Telegrammadresse: Kraftinob Berlin. Schluss Nachrichtenoffizier Berlin Nr. römisch 6 7846.

**English translation:**
> For the Intelligence Officer Berlin, the telegraphic address is: Kraftinob Berlin. End. Intelligence Officer Berlin No. Roman VI 7846.

---

## 10. `athen1915-10` — 30 December 1915 (Roll 854, f. 477, File B 25522)

**Header:** `++ berlindreibe , 30.12.1915 = an admiralstab dezernat b 3 mit der bitte um weiterbefoerderung an " militaerattachee deutsche gesandtschaft athen "=`
**Coverage:** `59/59` (100.0%) exact 5-digit Mackensen (`0` clerk slips, `0` unpublished lines, `0` involution tokens; `26960 = b603-69 Zukunft` independently attested in Galatz telegram `paaa-rz201-20085-img246-sb-mackensen`; `37153 = a533-71 -> b538-71 überwiesen` [unread `?` on Roll 759 f.669] and `77354 = b540-73 unterlassen` rest on Roll 854 f.477 only).

**Raw unedited decode:**
> für Nachricht(en) Stelle(n) Pass- Quelle unverzüglich Kolon (:) zu Telegramm 72 vom 29 Punkt (.) 12 Punkt (.) Kolon (:) bitte Zahlung en an die Nachrichtenoffizier / Nachrichten- Sofia überwiesen en Agenten 14 Komma (,) 16 Komma (,) 18 Komma (,) 20 Komma (,) 22 in Zukunft unterlassen Komma (,) da sonst doppelt drop the last letter (sign) Zahlung ein treten Punkt (.) Nachrichtenoffizier / Nachrichten- Sofia hat gleich s Telegramm Schluss Nachrichtenoffizier / Nachrichten- Berlin Nr. ro / rö m Punkt (.) 6 Strich (–) 8267

**Cleaned German reading:**
> Für Nachrichtenstelle Paß-Quelle unverzüglich: Zu Telegramm 72 vom 29.12.: Bitte Zahlungen an die Nachrichtenoffizier Sofia überwiesenen Agenten 14, 16, 18, 20, 22 in Zukunft unterlassen, da sonst Doppelzahlung [`doppelt` minus `-t` + `Zahlung`] eintreten [würde]. Nachrichtenoffizier Sofia hat gleiches Telegramm. Schluss Nachrichtenoffizier Berlin Nr. röm. 6 – 8267.

**English translation:**
> For Intelligence Station Pass-Quelle urgently: Regarding telegram 72 of 29 December: Please discontinue in future payments to Agents 14, 16, 18, 20, and 22 transferred to the Intelligence Officer Sofia, as otherwise double payments will occur. The Intelligence Officer Sofia has received the same telegram. End. Intelligence Officer Berlin No. Roman VI – 8267.

---

## 11. `athen1915-11` — 14 January 1916 (Roll 854, f. 521, File B 1123)

**Header:** `+ berlin dreibe , 14.1.1916 = an admiralstab der marine dezernat b 3 mit der bitte um weitergabe an " militaerattachee deutsche gesandtschaft athen "-`
**Status:** *decoded, not read* (pending maintainer `reading_review`; only the two groups of the place name remain open). **Coverage:** `12/14` (85.7%) exact 5-digit Mackensen (`0` clerk slips, `2` unpublished lines `11448` and `03817`, `0` involution tokens; `96115 = b152-61 bereitstellen`, `27340 = b402-73 Obersten`, `10230 = b302-02 Heeresleitung`, and `62714 = b140-27 Bauer` now in the published table from Roll 854 only).

**Raw unedited decode:**
> bitte Auto in `[Servis/Servie?]` drop the last letter (sign) `[ce?]` für Bauer bereitstellen Nachrichtenoffizier / Nachrichten- Berlin der Obersten Heeresleitung

**Cleaned German reading:**
> Bitte Auto in `[Service (= Serfice/Servia)]` für Bauer bereitstellen. Nachrichtenoffizier Berlin der Obersten Heeresleitung.

**English translation:**
> Please have a car ready in `[Service (Serfice/Servia)]` for Bauer. Intelligence Officer Berlin of the Supreme Army Command.

---

## 12. `athen1915-12` — 18 January 1916 (Roll 854, f. 539, File B 1412)

**Header:** `+ berlin dreibe , 18.1.1916 = an admiralstab dezernat b 3 mit der bitte um weiterbefoerderung folgenden telegramms - militaerattachee deutsche gesandtschaft athen =`
**Coverage:** `39/39` (100.0%) exact 5-digit Mackensen + `1/1` `qe-` letter involution (`0` clerk slips, `0` unpublished lines; `01019 = b190-10 Depesche(n)`, `27526 = b265-75 geboten`, and `62714 = b140-27 Bauer` ×3 now in the published table from Roll 854 only).

**Raw unedited decode:**
> ob Telegramm Nr. 17 Bauer in `<monastir>` noch getroffen Komma (,) ist zweifelhaft Punkt (.) Bauer hat wichtigst(e) e Depesche(n) für Gesandtschaft bei sich Punkt (.) Schutz Massnahmen von dort für Bauer erscheinen geboten en Schluss Nachrichtenoffizier / Nachrichten- Berlin Nr. ro / rö m Punkt (.) 6 Strich (–) 639

**Cleaned German reading:**
> Ob Telegramm Nr. 17 Bauer in Monastir noch getroffen [hat], ist zweifelhaft. Bauer hat wichtigste Depeschen für Gesandtschaft bei sich. Schutzmaßnahmen von dort für Bauer erscheinen geboten. Schluss Nachrichtenoffizier Berlin Nr. röm. 6 – 639.

**English translation:**
> It is doubtful whether telegram No. 17 still reached Bauer in Monastir. Bauer has very important dispatches for the Legation with him. Protective measures from your end for Bauer appear advisable. End. Intelligence Officer Berlin No. Roman VI – 639.

---

## Attribution & License

- **Codebook & Involution Reference:** George Lasry, *The WWI Cipher Repository* (https://ww1ciphers.com/chapter/satzbuch-mackensen and https://ww1ciphers.com/chapter/satzbuch-mackensen-letter-groups).
- **AI Assistance Credit:** Google Gemini (via Google Antigravity).
- **License:** MIT License — Copyright (c) 2026 (applies to original scripts, transcriptions, and commentary; Mackensen Satzbuch codebook values remain George Lasry's reconstruction on `ww1ciphers.com`).
