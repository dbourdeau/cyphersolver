# targets/athen1915 (Part 3) — Raw Decodes, Cleaned German Readings, and English Translations

This file pairs the **unedited deterministic decode** of each of the six newly added NARA RG 242 T1022 Roll 854 Athens telegrams (`athen1915-13` through `athen1915-18`, extending Part 1's `athen1915-01`..`05` and Part 2's `athen1915-06`..`12`; exact output of `replay_athen1915_part3.py`) with a **cleaned German reading** and an **English translation**.

**Prior-work note (24 December 2026):** All six frames (`ff. 450, 482, 520, 542, 549, 551`) were uploaded to George Lasry's *WWI Cipher Repository* (https://ww1ciphers.com/messages/sb-mackensen/x-sb-punkt-25742-athen) on 24 December 2026 as modern decryptions. This Part 3 reading provides an independent full-resolution NARA archival verification, adding exact decodes of the three five-digit serial codegroups left raw on `ww1ciphers.com` (`52595 = 725`, `54195 = 741`, `60296 = 802`) and a 5× native-resolution ink correction on `f.450` (`15358` printed directly in ink rather than a `15353` clerk slip).

Conventions:
- Plain words without brackets are exact published Mackensen Satzbuch lookups attributed to George Lasry's *WWI Cipher Repository* (https://ww1ciphers.com/chapter/satzbuch-mackensen), newly established 3-digit number-page values (`a955 = b955`, `a966 = b966`), or cleartext tokens on the telegram tape.
- `<word>` denotes a `qe-`-prefixed letter-by-letter reciprocal involution token (*Tafel eins*, https://ww1ciphers.com/chapter/satzbuch-mackensen-letter-groups), verified against the involution table by deterministic replay.
- `[word?]` denotes an unpublished Mackensen line inferred from its exact Bukarest `page-line` alphabetical bracket and German context.

---

## Primary NARA Roll 854 Scan Provenance (SHA-256)

| File | Frame | Date | Bytes | SHA-256 |
| --- | ---: | --- | ---: | --- |
| `T1022-0854-00450.tif` | 450 | 1915-12-14 | `35667022` | `a3697f3c7e77a0515cca06a810c109eb6445b0514ee6f0d37bf355d2b2c12163` |
| `T1022-0854-00482.tif` | 482 | 1916-01-02 | `35423558` | `f377329bb0ba5a45f8236edf769ef107c0ba98dc009402f5194678cc03dcf3d7` |
| `T1022-0854-00520.tif` | 520 | 1916-01-14 | `37249494` | `6b432ae4721e725dda1c49b4338ab0181c5fdef5852814eafd8d7336188c49ef` |
| `T1022-0854-00542.tif` | 542 | 1916-01-19 | `37371222` | `cc56c4be7dfb0e3c92c1157f0a0874ad1ce4c5ea58484b0e21a06a6a2a810ca0` |
| `T1022-0854-00549.tif` | 549 | 1916-01-20 | `37249494` | `f83b858836cf398b66738c7e53e5557a94b1eaa80531a1e05d61f1097f5ec564` |
| `T1022-0854-00551.tif` | 551 | 1916-01-21 | `36519118` | `5fa50647ef1427394dabd43ddb4be761b276a668f0d9a25355a3451be9b177eb` |

---

## 13. `athen1915-13` — 14 December 1915 (forwarded 15 December 1915; Roll 854, f. 450, File B 24405)

**Header:** `+ berlindreib .+ an adm st . dezernat b 3 mit der bitte um weitergabe = militaerattachee deutsche gesandtschaft athen =`
**Status:** **Read in full** (`35/35` = `100.0%` exact 5-digit Mackensen; `0` clerk slips — 5× ink audit confirms `15358` `wiederholen` and `55084` `Salonik` directly in ink on both primary strip and `vergleich`; `0` unpublished lines; `0` involution tokens).

**Raw unedited decode:**
> für Nachricht(en) Stelle(n) Pass- Quelle unverzüglich Kolon (:) zu Telegramm 53 Punkt (.) letzt(e) r Absatz (Alinea) von Kolon (:) Agent 13 geht morgen Salonik I Komma (,) an verstümmelt Punkt (.) bitte wiederholen Schluss Nachrichtenoffizier / Nachrichten- Berlin Nr. ro / rö mi sch 6

**Cleaned German reading:**
> Für Nachrichtenstelle Paß-Quelle unverzüglich: Zu Telegramm 53. Letzter Absatz von: „Agent 13 geht morgen Saloniki“, an verstümmelt. Bitte wiederholen. Schluss Nachrichtenoffizier Berlin Nr. römisch 6.

**English translation:**
> For Intelligence Station Pass-Quelle urgent: Regarding Telegram 53. The last paragraph, from "Agent 13 goes tomorrow [to] Salonika" onwards, arrived garbled. Please repeat. End. Intelligence Officer Berlin No. Roman VI.

---

## 14. `athen1915-14` — 2 January 1916 (Roll 854, f. 482, File B 77)

**Header:** `.+ berlindreibe .+ an admiralstab dezernat b 3 mit der bitte um weitergabe folgenden telegramms : militaerattachee deutsche gesandtschaft athen =`
**Status:** **Read in part** (`61/67` = `91.0%` exact 5-digit Mackensen; `0` clerk slips; `6` tightly bracketed unpublished lines including `34253 = a533-42 -> b538-42 [überschreiten?]` re-confirming `Athens 533 = Bukarest 538`; `0` involution tokens — `ge` before `92936` is the plain German participial prefix, not a `qe-` token).

**Raw unedited decode:**
> für Nachricht(en) Stelle(n) Pass- Quelle unverzüglich Kolon (:) zu Nr. 77 vom 31 Punkt (.) 12 Punkt (.) Agent 24 ist an Nachrichtenoffizier / Nachrichten- Sofia abgegeben Punkt (.) bitte nochmals kein e zahlung für Nachrichtenoffizier / Nachrichten- Sofia `[leisten?]` Punkt (.) endlich `[Summen?]` sämtlich er für Sofia ge `[machten?]` `[Ausgabe?]` n draht Punkt (.) Draht Komma (,) wie ihre hülfs drop the last letter (sign) s `[Kräfte?]` Bauer Reise und wo er die griechisch Grenze `[überschreiten?]` soll Punkt (.) Schluss Nachrichtenoffizier / Nachrichten- Berlin Nr. ro / rö m Punkt (.) 6 Strich (–)

**Cleaned German reading:**
> Für Nachrichtenstelle Paß-Quelle unverzüglich: Zu Nr. 77 vom 31.12.: Agent 24 ist an Nachrichtenoffizier Sofia abgegeben. Bitte nochmals, keine Zahlung für Nachrichtenoffizier Sofia `[leisten]`. Endlich `[Summen]` sämtlicher für Sofia ge`[machten]` `[Ausgabe]`n draht[en]. Draht[et], wie Ihre Hülfs`[kräfte]` [vgl. 29130 `Hülfe` minus `-e` + `s`] Bauer[s] Reise [regeln] und wo er die griechische Grenze `[überschreiten]` soll. Schluss Nachrichtenoffizier Berlin Nr. röm. 6 –.

**English translation:**
> For Intelligence Station Pass-Quelle urgent: Regarding No. 77 of 31 December: Agent 24 has been handed over to the Intelligence Officer Sofia. Once again, please `[make]` no payment for the Intelligence Officer Sofia. Finally, wire the `[totals]` of all `[expenses]` `[incurred]` for Sofia. Wire how your auxiliary `[staff]` [will arrange] Bauer's journey and where he is to `[cross]` the Greek border. End. Intelligence Officer Berlin No. Roman VI –.

---

## 15. `athen1915-15` — 14 January 1916 (Roll 854, f. 520, File B 1122)

**Header:** `+ berlin dreibe , 14.1.1916 = an admiralstab der marine dezernat b 3 mit der bitte um weitergabe an " militaerattachee deutsche gesandtschaft athen "-`
**Status:** **Read in full** (`32/32` = `100.0%` exact 5-digit Mackensen; `0` clerk slips; `0` unpublished lines; `0` involution tokens; plain serial `543`).

**Raw unedited decode:**
> für Nachricht(en) Stelle(n) Pass- Quelle unverzüglich Kolon (:) zu Nr. 4 vom 5 Punkt (.) Januar reis t Bauer 15 Punkt (.) 1 Punkt (.) nach dort ab Schluss Nachrichtenoffizier / Nachrichten- Berlin Nr. ro / rö m Punkt (.) 6 Strich (–) 543

**Cleaned German reading:**
> Für Nachrichtenstelle Paß-Quelle unverzüglich: Zu Nr. 4 vom 5. Januar: Bauer reist 15.1. nach dort ab. Schluss Nachrichtenoffizier Berlin Nr. röm. 6 – 543.

**English translation:**
> For Intelligence Station Pass-Quelle urgent: Regarding No. 4 of 5 January: Bauer departs for your location on 15 January. End. Intelligence Officer Berlin No. Roman VI – 543.

---

## 16. `athen1915-16` — 19 January 1916 (Roll 854, f. 542, File B 1520)

**Header:** `.+ berlindreibe 19./1. 1916 .+ an admiralstab dezernat b 3 mit der bitte um weitergabe folgenden telegramms = militaerattachee deutsche gesandtschaft athen =`
**Status:** **Read in full** (`25/25` = `100.0%` exact 5-digit Mackensen including `52595 = a955-25 -> b955-25 = 725`, left raw on `ww1ciphers.com`; `1/1` `qe-` letter involution `qeuociwnot -> aegypten` verified against the involution table; `0` clerk slips; `0` unpublished lines).

**Raw unedited decode:**
> für Nachricht(en) Stelle(n) Pass- Quelle unverzüglich zu Telegramm Nr. 20 Kolon (:) Agenten nicht nach `<aegypten>` senden Schluss Nachrichtenoffizier / Nachrichten- Berlin Nr. ro / rö m Punkt (.) 6 Strich (–) 725

**Cleaned German reading:**
> Für Nachrichtenstelle Paß-Quelle unverzüglich: Zu Telegramm Nr. 20: Agenten nicht nach Ägypten senden. Schluss Nachrichtenoffizier Berlin Nr. röm. 6 – 725.

**English translation:**
> For Intelligence Station Pass-Quelle urgent: Regarding Telegram No. 20: Do not send agents to Egypt. End. Intelligence Officer Berlin No. Roman VI – 725.

---

## 17. `athen1915-17` — 20 January 1916 (Roll 854, f. 549, File B 1656)

**Header:** `++ berlin dreibe , 20.1.1916 = an admiralstab dezernat b 3 mit der bitte um weitergabe folgenden telegramms - militaerattachee deutsche gesandtschaft a t h e n =`
**Status:** **Read in full** (`26/26` = `100.0%` exact 5-digit Mackensen including `54195 = a955-41 -> b955-41 = 741`, left raw on `ww1ciphers.com`, and 3× ink-verified `70816 = bis`; `0` clerk slips; `0` unpublished lines; `0` involution tokens).

**Raw unedited decode:**
> für Nachricht(en) Stelle(n) Pass- Quelle unverzüglich Punkt (.) ihre Telegramm e Nr. 11 bis 15 einschließlich hier nicht ein gegangen Schluss Nr. ro / rö m Punkt (.) 6 Strich (–) 741

**Cleaned German reading:**
> Für Nachrichtenstelle Paß-Quelle unverzüglich. Ihre Telegramme Nr. 11 bis 15 einschließlich hier nicht eingegangen. Schluss Nr. röm. 6 – 741.

**English translation:**
> For Intelligence Station Pass-Quelle urgent. Your telegrams No. 11 to 15 inclusive have not arrived here. End. No. Roman VI – 741.

---

## 18. `athen1915-18` — 21 January 1916 (Roll 854, f. 551, File B 1682)

**Header:** `++ berlin dreibe , 21.1.1916 = an admiralstab dezernat b 3 mit der bitte um weitergabe folgenden telegramms - militaerattachee deutsche gesandtschaft a t h e n =`
**Status:** **Read in full** (`29/29` = `100.0%` exact 5-digit Mackensen including newly established `60296 = a966-02 -> b966-02 = 802`, left raw on `ww1ciphers.com`; `4/4` `qe-` letter involution tokens verified against the involution table — `qedeturnys -> monastir`, `qelfesytu -> florina`, `qerosjygo -> service` [re-attesting `j -> v`], `qefusyrru -> larissa`; `0` clerk slips; `0` unpublished lines).

**Raw unedited decode:**
> für Nachricht(en) Stelle(n) Pass- Quelle unverzüglich Bauer reis t 22 Punkt (.) von `<monastir>` über `<florina>` `<service>` `<larissa>` Punkt (.) griechisch e Bedenken für ihn/ihm dringend notwendig Schluss Nachrichtenoffizier / Nachrichten- Berlin Nr. ro / rö m Punkt (.) 6 Strich (–) 802

*(Codebook note on `65414 = a146-54 -> b140-54`: `ww1ciphers.com/chapter/satzbuch-mackensen` lists `140-54` verbatim as `Bedenken`, duplicating `140-55 Bedenken`; `ww1ciphers.com`'s `f.551` page Footnote 3 corrects `b140-54` to **`Bedeckung`** ("escort", alphabetically between `140-53 Bedauern` and `140-55 Bedenken`), which is adopted in the cleaned German and English below.)*

**Cleaned German reading:**
> Für Nachrichtenstelle Paß-Quelle unverzüglich: Bauer reist 22. von Monastir über Florina, Service [Servia / Serfiçe], Larissa. Griechische Bedeckung [Codebuch-Tabelle `140-54` „Bedenken“] für ihn dringend notwendig. Schluss Nachrichtenoffizier Berlin Nr. röm. 6 – 802.

**English translation:**
> For Intelligence Station Pass-Quelle urgent: Bauer travels on the 22nd from Monastir via Florina, Servia, and Larissa. A Greek escort [codebook table `140-54` prints "Bedenken"; corrected to "Bedeckung"] for him is urgently needed. End. Intelligence Officer Berlin No. Roman VI – 802.

---

## Attribution & License

- **Codebook & Variant Reference:** George Lasry, *The WWI Cipher Repository* ([The Yellow "Mackensen" Satzbuch](https://ww1ciphers.com/chapter/satzbuch-mackensen), [Spelling names and words with letters](https://ww1ciphers.com/chapter/satzbuch-mackensen-letter-groups), and [SB Punkt 25742 (Athen)](https://ww1ciphers.com/messages/sb-mackensen/x-sb-punkt-25742-athen)).
- **AI Assistance Credit:** Google Gemini (via Google Antigravity).
- **License:** MIT License — Copyright (c) 2026 (applies to original scripts, transcriptions, and commentary; Mackensen Satzbuch codebook values remain George Lasry's reconstruction on `ww1ciphers.com`).
