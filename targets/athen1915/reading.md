# targets/athen1915 — Raw Decodes, Cleaned German Readings, and English Translations

This file pairs the **unedited deterministic decode** of each of the five NARA RG 242 T1022 Roll 854 Athens telegrams (exact output of `replay_athen1915.py`) with a **cleaned German reading** and an **English translation**. Conventions:
- Plain words without brackets are exact published Mackensen Satzbuch lookups attributed to George Lasry's *WWI Cipher Repository* (https://ww1ciphers.com/chapter/satzbuch-mackensen) or cleartext words on the telegram tape.
- `<word>` denotes a letter-by-letter reciprocal involution token (https://ww1ciphers.com/chapter/satzbuch-mackensen-letter-groups, extended with `b<->z` and `j->v`).
- `{sign}` denotes a 4-digit supplement grammatical sign (`081-51`, `081-52`).
- `[word?]` denotes an unpublished Mackensen line inferred from its exact Bukarest `page-line` alphabetical bracket and German context (`[open:...]` marks genuinely unresolved entries).
- `[slip:XXXXX=word]` marks a raw-ink adjacent-digit clerk transposition slip preserved unedited in `athen1915_messages.tsv`.

---

## Primary NARA Roll 854 Scan Provenance (SHA-256)

| File | Frame | Date | Bytes | SHA-256 |
| --- | ---: | --- | ---: | --- |
| `T1022-0854-00310.tif` | 310 | 1915-11-11 | `35910478` | `2e996816688189affdbb6ef208c0dbbb382e47c2b9b23a5d8013448b62d986b1` |
| `T1022-0854-00311.tif` | 311 | 1915-11-11 | `35910478` | `d227edf1f5769224ac726a4556ff40a130e462dc50b6edcbc8ae0a7d6e425e3f` |
| `T1022-0854-00312.tif` | 312 | 1915-11-11 | `35910478` | `d03838141f8153761c04ed4331210a4d22319be74d19782f9ead1452bcd4f9fe` |
| `T1022-0854-00438.tif` | 438 | 1915-12-12 | `35910478` | `12b2f6f9dd9ea0ccad26a929e925179dd1b21310dafcf32061eb0db6805bc19e` |
| `T1022-0854-00439.tif` | 439 | 1915-12-12 | `35788750` | `b158761aaa359332a1ab7e5f293589d54b2f818c6f29b9d73a7e9447b9f54953` |
| `T1022-0854-00447.tif` | 447 | 1915-12-14 | `35423558` | `86cd1d63f44ed02dc96006972e605aff69f66dd99d7a68231ff64d67045430bf` |
| `T1022-0854-00448.tif` | 448 | 1915-12-14 | `35910478` | `35dc8c69063f88af0af26d8703ba81e73f00325d6a060e69cfa838399557c3d2` |
| `T1022-0854-00475.tif` | 475 | 1915-12-29 | `34084542` | `c6c98277fe80e1970832353d9ae14635a34d04aa8b301eea4e44815f4b93e5b4` |
| `T1022-0854-00488.tif` | 488 | 1916-01-06 | `37371222` | `357190c48f01d53b7e97c7b6d05954cc1e9d1ca4b2665330754d0db33af0fe1e` |

---

## 1. `athen1915-01` — 11 November 1915 (Roll 854, ff. 310–312, File B 21444)

**Header:** `+ berlin 3 b 11/11 = an admiralstab dezernat b 3 = mit der bitte um weitergabe an mil .- att -- athen -- :`
**Coverage:** `95/106` (89.6%) exact 5-digit Mackensen + `2/2` 4-digit supplements + `13/13` unprefixed letter involution (`1` raw-ink clerk slip `88513->88531`, `10` unpublished lines).

**Raw unedited decode:**
> für Nachricht(en) Stelle(n) `<piraeus>` Kolon (:) zu Telegramm 34 vom acht(en) dieses Monat Kolon (:) `[Beobachtung(s)-?]` der `[Küste(n)?]` von `<antivari>` bis `<korfu>` und `[Salonik?]` bis `<enos>` Komma (,) ferner der `[klein?]` `<asiatischen>` küste von `<kum>` `<kalesi>` bis `<adana>` Punkt (.) insbesondere Landungs en und Vorbereitung dazu Absatz (Alinea) so dann ersuchen `{drop the last letter (sign)}` ich Nachricht(en) Dienst nach der `<syrischen>` und `<aegyptischen>` küste zur `[Beobachtung(s)-?]` des Raum es von `<adana>` bis `[Alexandrien?]` eingehend unter `[Wahrung?]` der `<absolut>` notwendig geheim Haltung vorbereiten Punkt (.) nur Vorbereitung `{drop the last two letters (sign)}` aber kein e `[Ausführung?]` und kein e fest en `[Abmachung?]` en Komma (,) ent sendung vom Agenten erst auf besonder- n Befehl Punkt (.) möglich e Verbindung en sind `[laufen?]` d telegraphisch zu melden Punkt (.) der Empfang dieses Telegramm s `[slip:88531=ist]` zu bestätigen Schluss Nr. 6381 `<nob>`

**Cleaned German reading:**
> Für Nachrichtenstelle Piraeus: Zu Telegramm 34 vom 8. dieses Monats: `[Beobachtung]` der `[Küsten]` von Antivari bis Korfu und `[Salonik]` bis Enos, ferner der `[klein]`asiatischen Küste von Kum Kalesi bis Adana. Insbesondere Landungen und Vorbereitungen dazu.
>
> Sodann ersuche ich, Nachrichtendienst nach der syrischen und ägyptischen Küste zur `[Beobachtung]` des Raumes von Adana bis `[Alexandrien]` eingehend unter `[Wahrung]` der absolut notwendigen Geheimhaltung vorzubereiten. Nur Vorbereitung, aber keine `[Ausführung]` und keine festen `[Abmachungen]`, Entsendung von Agenten erst auf besonderen Befehl. Mögliche Verbindungen sind `[laufend]` telegraphisch zu melden. Der Empfang dieses Telegramms `[ist]` zu bestätigen. Schluss Nr. 6381 N.O.B.

**English translation:**
> For Intelligence Station Piraeus: Regarding telegram 34 of the 8th of this month: `[Observation]` of the `[coasts]` from Antivari to Corfu and `[Salonika]` to Enos, and further of the `[Asia Minor]` coast from Kum Kalesi to Adana — especially landings and preparations for them.
>
> In addition, I request that you thoroughly prepare an intelligence service toward the Syrian and Egyptian coasts for the `[observation]` of the area from Adana to `[Alexandria?]`, while `[maintaining]` the absolutely necessary secrecy. Preparation only, but no `[execution]` and no firm `[agreements]`; dispatch of agents only upon special order. Possible lines of communication are to be reported `[continuously]` by telegraph. Receipt of this telegram `[is]` to be confirmed. End. No. 6381, N.O.B. (*Nachrichtenoffizier Berlin*).

---

## 2. `athen1915-02` — 12 December 1915 (Roll 854, ff. 438–439, File B 24219)

**Header:** `.+ berlindreib .+ an admiralstab dezernat b 3 mit der bitte um chiffrierte weitergabe folgenden telegramms : militaerattachee deutsche gesandtschaft athen =`
**Coverage:** `63/77` (81.8%) exact 5-digit Mackensen + `14/14` `qe-` letter involution (`0` numeric clerk slips, `14` unpublished lines).

**Raw unedited decode:**
> für Nachricht(en) von `<hoffmann>` an Nachricht(en) Offizier Berlin bitte `<code>` wie mit `<koenemann>` vereinbart benachrichtigt mit Adresse General `<kringb>` Berlin Punkt (.) absatz für Nachricht(en) Stelle(n) `<piraes>` Kolon (:) da nach Ihrer Meldung/meldet vom 18 Punkt (.) 11 Punkt (.) Nr. 39 von dort an `[klein?]` `[asiatisch?]` e küste Agenten nicht entsandt werden können / konnten Komma (,) bin ich mit Absicht küste von vor `<gelagerten>` `[griechisch?]` en `[Inseln?]` zu `[überwachen?]` einverstanden Punkt (.) `<mudros>` mit `[einzubeziehen?]` Komma (,) im übrig en `[Ausbau/Auswahl?]` `[überlassen?]` Punkt (.) absatz falls draht Verbindung von `<korfu>` nach `[Athen?]` `<funktioniert>` Komma (,) wird Vorschlag aus Süd/Süden West `[Albani-?]` en Agenten Nachricht(en) ueber `<korfu>` zu leiten Punkt (.) absatz nach `[Zeitungsmeldung?]` `[landen?]` `[Engländer?]` in `<kawala>` und besetzen `<milos>` als neue n `[Stützpunkt?]` Punkt (.) sofort ige Feststellung und draht Meldung/meldet Schluss `<nob>` Nr. `<roemisch>` 6 Punkt (.) 76 91 Punkt (.)

**Cleaned German reading:**
> Für Nachrichten von Hoffmann an Nachrichtenoffizier Berlin: Bitte Code wie mit Koenemann vereinbart benachrichtigt mit Adresse General `Kringb` Berlin.
>
> Für Nachrichtenstelle Pirae[u]s: Da nach Ihrer Meldung vom 18.11. Nr. 39 von dort an `[kleinasiatische]` Küste Agenten nicht entsandt werden können, bin ich mit Absicht, Küste von vorgelagerten `[griechischen]` `[Inseln]` zu `[überwachen]`, einverstanden. Mudros mit `[einzubeziehen]`, im übrigen `[Ausbau/Auswahl]` `[überlassen]`.
>
> Falls Drahtverbindung von Korfu nach `[Athen]` funktioniert, wird Vorschlag [gemacht], aus Südwest-`[Albanien]` Agentennachrichten über Korfu zu leiten.
>
> Nach `[Zeitungsmeldung]` `[landen]` `[Engländer]` in Kawala und besetzen Milos als neuen `[Stützpunkt]`. Sofortige Feststellung und Drahtmeldung. Schluss N.O.B. Nr. römisch 6. 7691.

**English translation:**
> For messages from Hoffmann to the Intelligence Officer Berlin: Please use the code as agreed with Koenemann, addressed to General `Kringb`, Berlin.
>
> For Intelligence Station Piraeus: Since according to your report No. 39 of 18 November agents cannot be dispatched from there to the `[Asia Minor]` coast, I agree with the intention to `[observe]` the coast from offshore `[Greek]` `[islands]`. Mudros is to be `[included]`; otherwise `[implementation/selection]` is `[left to your discretion]`.
>
> If the telegraph connection from Corfu to `[Athens]` is functioning, it is proposed to route agent reports from southwest `[Albania]` via Corfu.
>
> According to `[press reports]`, `[the British]` `[are landing]` at Kavala and occupying Milos as a new `[base]`. Immediate verification and telegraphic report requested. End. N.O.B. No. Roman VI. 7691.

---

## 3. `athen1915-03` — 14 December 1915 (Roll 854, ff. 447–448, File B 24389)

**Header:** `+ berlindreibe 14/12 . 1915 = an adm . st dezernat b 3 = mit der bitte um weitergabe - militaerattachee deutsche gesandtschaft athen -`
**Coverage:** `64/73` (87.7%) exact 5-digit Mackensen + `11/11` `qe-` letter involution (`1` raw-ink numeric clerk slip `21438->21348`, `1` front prefix typo `gehekf` corrected to `qehekf` on verso `f.448`, `8` unpublished lines).

**Raw unedited decode:**
> für Nachricht(en) Stelle(n) Pass- Quelle unverzüglich Kolon (:) Agent 14 `<nicandros>` `<merzanis>` `<kavala>` und Agent 16 `<angelos>` `<wafias>` `<drama>` werden an Nachrichtenoffizier / Nachrichten- Sofia Komma (,) Major `<friderici>` `[abgegeben?]` der Nachrichtendienst gegen Ente te (ordinal) Truppen in `[Richtung?]` `[Salonik?]` I und `<kavala>` `[leitet?]` Punkt (.) bitte `[slip:21348=sofort]` hierher `[finanz?]` I `[ellen?]` `[Abmachung?]` en draht Komma (,) die mit diesen beide n Agenten vereinbart sind Punkt (.) mit `<mathilde>` `<kohl*>` `<kavala>` und Agenten Nr. 14 und 16 wird Nachrichtenoffizier / Nachrichten- Sofia und Verbindung `[aufnehmen?]` Schluss Nachrichtenoffizier / Nachrichten- Nr. ro / rö mi sch 6 Strich (–) 76 90

**Cleaned German reading:**
> Für Nachrichtenstelle Paß-Quelle unverzüglich: Agent 14 Nicandros Merzanis (Kavala) und Agent 16 Angelos Wafias (Drama) werden an Nachrichtenoffizier Sofia, Major Friderici, `[abgegeben]`, der Nachrichtendienst gegen Entente-Truppen in `[Richtung]` `[Salonik]`i und Kavala `[leitet]`. Bitte `[sofort]` hierher `[finanz]`i`[ellen]` `[Abmachungen]` drahten, die mit diesen beiden Agenten vereinbart sind. Mit Mathilde Kohl (Kavala) und Agenten Nr. 14 und 16 wird Nachrichtenoffizier Sofia und [vgl. 540-06: unmittelbar?] Verbindung `[aufnehmen]`. Schluss Nachrichtenoffizier Nr. römisch 6 – 7690.

**English translation:**
> For Intelligence Station Pass-Quelle urgently: Agent 14, Nicandros Merzanis (Kavala), and Agent 16, Angelos Wafias (Drama), are being `[transferred]` to the Intelligence Officer Sofia, Major Friderici, who `[directs]` intelligence against Entente troops in the `[direction]` of `[Saloniki]` and Kavala. Please wire here `[immediately]` the `[financial]` `[agreements]` concluded with these two agents. With Mathilde Kohl (Kavala) and Agents No. 14 and 16, the Intelligence Officer Sofia will `[establish]` contact [note on `70654 = b540-06`: published as `und`; context/alphabetical position also fits `directly`]. End. Intelligence Officer No. Roman VI – 7690.

---

## 4. `athen1915-04` — 29 December 1915 (Roll 854, f. 475, File B 25449)

**Header:** `.+ berlindreibe .+ an admiralstab b 3 mit der bitte um weitergabe = berlin , den 29. 12. 1915 = militaerattachee deutsche gesandtschaft athen =`
**Coverage:** `35/36` (97.2%) exact 5-digit Mackensen (`0` clerk slips, `1` unpublished line `13019 = b191-30 [do?]`, `0` letter involution tokens).

**Raw unedited decode:**
> für Nachricht(en) Stelle(n) Pass- Quelle unverzüglich Kolon (:) zu `[do?]` r (letter) tig em Telegramm Nr. 10 vom 28 12 Kolon (:) Name(n) der Häfen verstümmelt angekommen Komma (,) noch einmal draht Schluss Nachrichtenoffizier / Nachrichten- Berlin Nr. ro / rö mi sch 6 Strich (–) 8236

**Cleaned German reading:**
> Für Nachrichtenstelle Paß-Quelle unverzüglich: Zu `[do]`rtigem Telegramm Nr. 10 vom 28.12.: Namen der Häfen verstümmelt angekommen, noch einmal drahten. Schluss Nachrichtenoffizier Berlin Nr. römisch 6 – 8236.

**English translation:**
> For Intelligence Station Pass-Quelle urgently: Regarding your telegram No. 10 of 28 December: The names of the ports arrived garbled; wire again. End. Intelligence Officer Berlin No. Roman VI – 8236.

---

## 5. `athen1915-05` — 6 January 1916 (Roll 854, f. 488, File B 414)

**Header:** `+ berlindreibe 6/1 1916 = an admiralstab dezernat b 3 mit der bitte um weitergabe - militaerattachee deutsche gesandtschaft athen`
**Coverage:** `66/75` (88.0%) exact 5-digit Mackensen + `4/4` `qe-` letter involution (`0` clerk slips, `9` unpublished lines).

**Raw unedited decode:**
> für Nachricht(en) Stelle(n) Pass- Quelle unverzüglich Kolon (:) a / Aa welch- Agenten sind augenblicklich in Italien Frage / fraglich b welch- Vorbereitung für Landungs Komma (,) `[Unterkunft/Unterbringung?]` und `[Verteidigung?]` `[seitens?]` Ente te (ordinal) werden auf `<chalchidice>` getroffen Frage / fraglich er `[höhen?]` drop the last letter (sign) te (ordinal) `[Aufmerksamkeit?]` dort hin `[lenken?]` Komma (,) Meldung/meldet darüber hierher Punkt (.) c (letter) von wem sind `[open:Sa...?]` drop the last three letters (sign) Komma (,) `<symi>` und `<budrum>` `[besetzt?]` Frage / fraglich d ist dort ein gründe bekannt für Besetzung von `<castellorizo>` durch `[Franzosen?]` Frage / fraglich Schluss Nachrichtenoffizier / Nachrichten- Berlin Nr. ro / rö m Punkt (.) 6 Strich (–) 210 221

**Cleaned German reading:**
> Für Nachrichtenstelle Paß-Quelle unverzüglich:
> a) Welche Agenten sind augenblicklich in Italien?
> b) Welche Vorbereitungen für Landungs-, `[Unterbringungs-]` und `[Verteidigungszwecke]` `[seitens]` Entente werden auf Chalchidice getroffen? Er`[höh]`te `[Aufmerksamkeit]` dorthin `[lenken]`, meldet darüber hierher.
> c) Von wem sind `[open:Sa... minus 3 Buchstaben]`, Symi und Budrum `[besetzt]`?
> d) Ist dort ein Grund bekannt für Besetzung von Castellorizo durch `[Franzosen]`?
> Schluss Nachrichtenoffizier Berlin Nr. röm. 6 – 210 221.

**English translation:**
> For Intelligence Station Pass-Quelle urgently:
> (a) Which agents are currently in Italy?
> (b) What preparations for landing, `[quartering?]`, and `[defense?]` `[on the part of]` the Entente are being made on Chalkidiki? `[Direct]` `[heightened]` `[attention]` there, and report on this here.
> (c) By whom are `[open:Sa... minus 3 letters]`, Symi, and Bodrum `[occupied]`?
> (d) Is any reason known there for the occupation of Castellorizo by `[the French]`?
> End. Intelligence Officer Berlin No. Roman VI – 210 221.

---

## Attribution & License

- **Codebook reference:** George Lasry, *The WWI Cipher Repository*, https://ww1ciphers.com/chapter/satzbuch-mackensen and https://ww1ciphers.com/chapter/satzbuch-mackensen-letter-groups.
- **AI assistance credit:** Google Gemini (via Google Antigravity).
- **License:** MIT License — Copyright (c) 2026 (applies to original scripts, transcriptions, and commentary; Mackensen Satzbuch codebook values remain George Lasry's reconstruction on `ww1ciphers.com`).
