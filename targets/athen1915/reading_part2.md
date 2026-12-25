# targets/athen1915 (Part 2) — Raw Decodes, Cleaned German Readings, and English Translations

This file pairs the **unedited deterministic decode** of each of the seven remaining catalogued NARA RG 242 T1022 Roll 854 Athens telegrams (`athen1915-06` through `athen1915-12`, extending Part 1's `athen1915-01` through `athen1915-05`; exact output of `replay_athen1915_part2.py`) with a **cleaned German reading** and an **English translation**. Conventions:
- Plain words without brackets are exact published Mackensen Satzbuch lookups attributed to George Lasry's *WWI Cipher Repository* (https://ww1ciphers.com/chapter/satzbuch-mackensen) or cleartext tokens on the telegram tape.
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
**Coverage:** `46/55` (83.6%) exact 5-digit Mackensen + `2/2` 4-digit supplement signs (`0158 = 080-15`, `1518 = 081-51`) (`1` raw-ink clerk slip `47241 -> 67241 = Pass`, `6` unpublished lines, `1` unmapped geographical codegroup `54078` ×2).

**Raw unedited decode:**
> `[Melde-?]` `[open:geo a785-40]` Draht zwei ten (ordinal) November Kolon (:) Süd/Süden 70 ist zuverlässig er Agent unserem Stelle(n) Komma (,) hat Reise Auftrag gemäss ausgesandt Angabe / angegeben n sind glaubwürdig Punkt (.) bitte sein Rückkehr nach `[open:geo a785-40]` er möglich en Punkt (.) sein Name(n) ist `[Doktor?]` `[open:Lo../Lu..?]` `[Österreicher?]` aus `[Alexandria/Alexandrien?]` er Reise `{past participle (sign)}` auf `[slip:67241=Pass]` `[Wagen?]` `{drop the last letter (sign)}` ner drahtet Schluss Berlin drei b n 508

**Cleaned German reading:**
> `[Melde-?]` `[open:geo a785-40]` Draht 2. November: Süd 70 ist zuverlässiger Agent unserer Stelle, hat Reise auftragsgemäß ausgesandt [ausgeführt], Angaben sind glaubwürdig. Bitte seine Rückkehr nach `[open:geo a785-40]` ermöglichen. Sein Name ist `[Doktor?]` `[open:Lo../Lu..?]`, `[Österreicher?]` aus `[Alexandria/Alexandrien?]`; er gereist [reiste] auf `[Pass]` `[Wage]`ner. Drahtet. Schluss Berlin 3 b Nr. 508.

**English translation:**
> `[Regarding?]` `[open:geo a785-40]` wire of 2 November: "Süd 70" is a reliable agent of our office, undertook the journey in accordance with orders, and his statements are credible. Please facilitate his return to `[open:geo a785-40]`. His name is `[Dr.?]` `[open:Lo../Lu..?]`, an `[Austrian?]` from `[Alexandria?]`; he traveled on a `[passport]` in the name of `[Wage]`ner. Wire back. End. Berlin III b No. 508.

---

## 7. `athen1915-07` — 29 November 1915 (Roll 854, f. 410, File B 23084)

**Header:** `berlindreib .+ es wird ergebenst gebeten , nachstehendes telegramm weiter gelangen zu lassen : militaer - attache deutsche gesandtschaft athen :`
**Coverage:** `13/14` (92.9%) exact 5-digit Mackensen (`0` clerk slips, `1` unpublished line `71916 = b165-19 [gebeten/erbeten?]`, `0` involution tokens).

**Raw unedited decode:**
> Telegramm Nr. 9 verstümmelt angekommen Punkt (.) Wiederholung wird `[gebeten/erbeten?]` Schluss drei b st n 564

**Cleaned German reading:**
> Telegramm Nr. 9 verstümmelt angekommen. Wiederholung wird `[erbeten/gebeten]`. Schluss 3 b St. Nr. 564.

**English translation:**
> Telegram No. 9 arrived garbled. Repetition is `[requested]`. End. III b, St. No. 564.

---

## 8. `athen1915-08` — 13 December 1915 (Roll 854, ff. 443–445, File B 24300)

**Header:** `+ berlindreibe 13/12 1915 = an adm . dezernat b 3 = mit der bitte um weitergabe - militaerattachee deutsche gesandtschaft athen =`
**Coverage:** `76/82` (92.7%) exact 5-digit Mackensen + `4/4` `qe-` letter involution (`1` raw-ink clerk slip `68811 -> 68841 = Pass-`, `5` unpublished lines).

**Raw unedited decode:**
> Agent Nr. 2 der Nachricht(en) Stelle(n) `[slip:68841=Pass-]` Quelle unverzüglich Komma (,) `<ino>` `<nahama>` Komma (,) ist bereit s von Pass- Quelle unverzüglich auf Schiff und in Italien als Spion a gen drop the last letter (sign) `[verdächtig?]` `[behandelt?]` Komma (,) meldet aus Schweiz Komma (,) dass in `[Räumen?]` der Gesandtschaft oder unter im Nachrichtendienst Bescheid `[Verrät?]` er sein müssen drop the last letter (sign) Komma (,) da nur so Italien von seinen / seiner sendung Kenntnis haben `[konnte/könnte?]` Komma (,) `<nahama>` wird zu Nachrichtenoffizier / Nachrichten- Berlin beordert und dann voraussichtlich Major `<friderici>` Nachrichtenoffizier / Nachrichten- Sofia zu genutzt drop the last letter (sign) werden Schluss Nachrichtenoffizier / Nachrichten- Berlin Nr. ro / rö mi sch 6 7746

**Cleaned German reading:**
> Agent Nr. 2 der Nachrichtenstelle `[Pass-]`Quelle unverzüglich, Ino Nahama, ist bereits von Paß-Quelle unverzüglich auf Schiff und in Italien als Spionage`[verdächtig?]` `[behandelt?]` worden, meldet aus [der] Schweiz, dass in `[Räumen?]` der Gesandtschaft oder unter im Nachrichtendienst Bescheid [Wissenden] ein `[Verrät]`er sein müsse, da nur so Italien von seiner Sendung Kenntnis haben `[konnte/könnte]`. Nahama wird zu Nachrichtenoffizier Berlin beordert und dann voraussichtlich Major Friderici, Nachrichtenoffizier Sofia, zu`genutzt`[vgl. b277-74: `gesandte` minus 1 Buchstabe = `gesandt`?] werden. Schluss Nachrichtenoffizier Berlin Nr. römisch 6 7746.

**English translation:**
> Agent No. 2 of Intelligence Station `[Pass-]`Quelle urgent, Ino Nahama, was already `[treated?]` as a `[suspected?]` spy on board ship from Pass-Quelle urgent and in Italy; he reports from Switzerland that there must be a `[traitor]` within the `[premises?]` of the Legation or among those knowledgeable in the intelligence service, as that is the only way Italy `[could]` have had knowledge of his mission. Nahama is being ordered to the Intelligence Officer Berlin and will then probably be `[assigned/sent — note on 67427 = b277-74]` to Major Friderici, Intelligence Officer Sofia. End. Intelligence Officer Berlin No. Roman VI 7746.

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
**Coverage:** `56/59` (94.9%) exact 5-digit Mackensen (`0` clerk slips, `3` unpublished lines including `37153 = a533-71 -> b538-71 [überwiesen?]`, `0` involution tokens).

**Raw unedited decode:**
> für Nachricht(en) Stelle(n) Pass- Quelle unverzüglich Kolon (:) zu Telegramm 72 vom 29 Punkt (.) 12 Punkt (.) Kolon (:) bitte Zahlung en an die Nachrichtenoffizier / Nachrichten- Sofia `[überwiesen?]` en Agenten 14 Komma (,) 16 Komma (,) 18 Komma (,) 20 Komma (,) 22 in `[Zukunft?]` `[unterlassen?]` Komma (,) da sonst doppelt drop the last letter (sign) Zahlung ein treten Punkt (.) Nachrichtenoffizier / Nachrichten- Sofia hat gleich s Telegramm Schluss Nachrichtenoffizier / Nachrichten- Berlin Nr. ro / rö m Punkt (.) 6 Strich (–) 8267

**Cleaned German reading:**
> Für Nachrichtenstelle Paß-Quelle unverzüglich: Zu Telegramm 72 vom 29.12.: Bitte Zahlungen an die Nachrichtenoffizier Sofia `[überwiesen]`en Agenten 14, 16, 18, 20, 22 in `[Zukunft]` `[unterlassen]`, da sonst Doppelzahlung [`doppelt` minus `-t` + `Zahlung`] eintreten [würde]. Nachrichtenoffizier Sofia hat gleiches Telegramm. Schluss Nachrichtenoffizier Berlin Nr. röm. 6 – 8267.

**English translation:**
> For Intelligence Station Pass-Quelle urgently: Regarding telegram 72 of 29 December: Please `[discontinue]` in `[future]` payments to Agents 14, 16, 18, 20, and 22 `[transferred]` to the Intelligence Officer Sofia, as otherwise double payments will occur. The Intelligence Officer Sofia has received the same telegram. End. Intelligence Officer Berlin No. Roman VI – 8267.

---

## 11. `athen1915-11` — 14 January 1916 (Roll 854, f. 521, File B 1123)

**Header:** `+ berlin dreibe , 14.1.1916 = an admiralstab der marine dezernat b 3 mit der bitte um weitergabe an " militaerattachee deutsche gesandtschaft athen "-`
**Status:** *decoded, not read* (both sentences still rely on unpublished Mackensen lines). **Coverage:** `9/14` (64.3%) exact 5-digit Mackensen (`0` clerk slips, `5` unpublished lines all tightly bracketed alphabetically, `0` involution tokens; `62714 = b140-27 Bauer` now published on `ww1ciphers.com/chapter/satzbuch-mackensen`).

**Raw unedited decode:**
> bitte Auto in `[Servis/Servie?]` drop the last letter (sign) `[ce?]` für Bauer `[bereitstellen/bereithalten?]` Nachrichtenoffizier / Nachrichten- Berlin der `[obersten?]` `[Heeresleitung?]`

**Cleaned German reading:**
> Bitte Auto in `[Service (= Serfice/Servia)]` für Bauer `[bereitstellen/bereithalten]`. Nachrichtenoffizier Berlin der `[obersten]` `[Heeresleitung]`.

**English translation:**
> Please `[have]` a car `[ready]` in `[Service (Serfice/Servia)]` for Bauer. Intelligence Officer Berlin of the `[Supreme]` `[Army Command]`.

---

## 12. `athen1915-12` — 18 January 1916 (Roll 854, f. 539, File B 1412)

**Header:** `+ berlin dreibe , 18.1.1916 = an admiralstab dezernat b 3 mit der bitte um weiterbefoerderung folgenden telegramms - militaerattachee deutsche gesandtschaft athen =`
**Coverage:** `37/39` (94.9%) exact 5-digit Mackensen + `1/1` `qe-` letter involution (`0` clerk slips, `2` unpublished lines: `01019`, `27526`; `62714 = b140-27 Bauer` ×3 now published on `ww1ciphers.com/chapter/satzbuch-mackensen`).

**Raw unedited decode:**
> ob Telegramm Nr. 17 Bauer in `<monastir>` noch getroffen Komma (,) ist zweifelhaft Punkt (.) Bauer hat wichtigst(e) e `[Depeschen?]` für Gesandtschaft bei sich Punkt (.) Schutz Massnahmen von dort für Bauer erscheinen `[gebot?]` en Schluss Nachrichtenoffizier / Nachrichten- Berlin Nr. ro / rö m Punkt (.) 6 Strich (–) 639

**Cleaned German reading:**
> Ob Telegramm Nr. 17 Bauer in Monastir noch getroffen [hat], ist zweifelhaft. Bauer hat wichtigste `[Depeschen]` für Gesandtschaft bei sich. Schutzmaßnahmen von dort für Bauer erscheinen `[gebot]`en. Schluss Nachrichtenoffizier Berlin Nr. röm. 6 – 639.

**English translation:**
> It is doubtful whether telegram No. 17 still reached Bauer in Monastir. Bauer has very important `[dispatches]` for the Legation with him. Protective measures from your end for Bauer appear `[advisable]`. End. Intelligence Officer Berlin No. Roman VI – 639.

---

## Attribution & License

- **Codebook & Involution Reference:** George Lasry, *The WWI Cipher Repository* (https://ww1ciphers.com/chapter/satzbuch-mackensen and https://ww1ciphers.com/chapter/satzbuch-mackensen-letter-groups).
- **AI Assistance Credit:** Google Gemini (via Google Antigravity).
- **License:** MIT License — Copyright (c) 2026 (applies to original scripts, transcriptions, and commentary; Mackensen Satzbuch codebook values remain George Lasry's reconstruction on `ww1ciphers.com`).
