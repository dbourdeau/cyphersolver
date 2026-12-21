# Arabic-script ciphertext: review of all searches and the next plan (18 Dec 2026)

A plan, not a sweep. No leads, catalogue rows or pages were added. Written after reading every Arabic, Persian, Ottoman and
Geniza sweep folder in `research/` (about 90), the 41 Arabic-script catalogue entries and the 30 open Arabic-script leads.

## Where we stand

**Catalogue (41 entries).** Pre-1400: PERF 844 / P.Vindob. A.P. 11016 (9th c., 2832), Geniza 3860, 2883, 2884, 3855
(about 1100-1200), Berlin or. oct. 3629 (1217/18, 2886), BnF Arabe 1966 (1332, 2890), Penn LJS 51 (about 1360, 3938,
3942). After 1400: colophon names, Sacromonte Lead Book 17, Ismaili and Hamdani secret scripts, Gordon 1884, Ottoman
telegrams 1898-1921 (Koç HPBK, PAAA), Syrian and Jordanian telegrams 1930-1951.

**What is exhausted (do not redo).**

| Route | Folder |
|---|---|
| Princeton Geniza Project: bulk dump by terms and tags, transcriptions, 3,630 non-letter documents screened on images | `sweep_2026-11-25_geniza_thorough`, `-26_geniza_followup`, `-26_geniza_image_screen` |
| Friedberg by language/script, NLI Ktiv terms, AIU leaves | `sweep_2026-11-26_nli_geniza`, `-26_ktiv` |
| Digital Scriptorium: all 10,277 Arabic-script detail records | `sweep_2026-11-30_ds_crawl` |
| YEK / Süleymaniye, signed in, about 70 terms and classes | `sweep_2026-11-24_arabic_treatises`, `-25_yek_massive`, `-26_yek_scanned` |
| Durham Abbas Hilmi II (HIL/23, 49, 64, 65, 99, 202, 203, 274) | `sweep_2026-11-15_wave16_durham`, `-25_ottoman_egypt_durham` |
| Printed catalogues: Ahlwardt, Pertsch, Munich, Vienna, Leipzig, Leiden (Witkam 1-25), De Slane, Hitti, about 60 more | `sweep_2026-11-15_arabic`, `-16_arabic_2`, `-30_leiden_witkam`, `-30_gotha_arabic` |
| Treatises: Mrayati vols 1-2, Qalqashandi vol. 9 (all worked examples are solved on the page) | `sweep_2026-11-27_muslimheritage_cryptology`, `-12-04_qalqashandi_chancery` |
| Literature: Bingöl, Azizi, Tazi abstracts, Bohak, Akkerman, Ben-Bassat | `sweep_2026-11-30_arabic_literature`, `-11-25_geniza_literature` |
| Haram al-Sharif documents, Topkapı public sources, BOA open routes | `sweep_2026-11-27_haram_documents`, `-28_topkapi`, `-12-02_boa` |

**The lesson of these sweeps.** Catalogue text is used up. Every text search finds the same things: keys, treatises,
talismans and coded colophon names. Both pre-1000 finds came from looking at images (PERF 844) or from a cataloguer's
aside (LJS 51). The earlier sweeps say this themselves: text-length ciphertext "is not described in the records, so the
notes cannot find it". So the next work is screening images where the age is right, and opening the portals that
blocked scripts but that Chrome can reach.

## The plan, ranked

Value = how old the material is × the chance of unread text-length ciphertext × whether we can reach it from here.

### Tier 1: pre-1400, images online, a method that has worked

1. **Geniza letters image screen.** About 11,000 Princeton Geniza Project letters (about 22,000 images, 10th-13th c.)
   were left out of the 26 Nov screen, which took only non-letter leaves. Yet 3 of the 13 known Geniza ciphers sit inside
   letters (Ibn Ezra T-S 13J18.19, Qus 2883, T-S NS J479). Method, already tested: CUDL IIIF by curl, contact sheets of
   6-8 leaves, a log for each sheet, suspects looked at full size, every verso rotated before calling it a script (5 of 8
   earlier "new scripts" were upside-down Hebrew). That method found 8 of the 9 known ciphers in its pool. Order: India
   Book and Ḥalfon/Madmūn letters, then the Ibn Ezra and Ḥalfon circle, then dated letters by decade. At most 2
   image agents at once, writing output as they go (`agent-rate-limit` lesson). Expected yield: the best of any route
   for 10th-13th c. Arabic-script ciphertext.
2. **Vienna Arabic papyri and early paper (ÖNB Papyrussammlung).** About 17,000 Arabic papyri and 17,000 papers; PERF
   844 came from here, and Mellon's "Papyri of the Early Arab Period Online" phases are putting them online. Routes that
   work: Primo guest REST with the Papyrus facet (`sweep_2026-11-15_arabic/part_B.md`) to list items that have images,
   and `api.onb.ac.at/iiif/presentation/v3/manifest/DTL_<id>`. Screen on contact sheets for lines that are not Arabic
   script: sign rows, number rows, alphabet tables. Then the same for Michigan APIS and the Berlin and Heidelberg papyri
   (Heidelberg needs Chrome because of Anubis). This is the only route that could find something older than PERF 844.
3. **Bodleian Laud Or. 139, f. 101a** (lead 2893, 13th-14th c. Galen copy; Savage-Smith calls it "undeciphered
   writing"). Digital Bodleian shows 3 selected images (Biblissima manifest). Check whether f. 101a is one of them, which
   takes one look. If it is not, the leaf stays blocked: we do not request images.

### Tier 2: named unread items behind portals Chrome can now reach

4. **Qalamos in Chrome** (about 130,000 Oriental manuscript records in German libraries). Retry; the last tries were
   network resets, not a CAPTCHA. Search the full text for Geheimschrift, chiffriert, Chiffre, Geheimalphabet,
   rätselhafte Zeichen and the Arabic terms. Opens Wetzstein II 203 and or. oct. 1474 too.
5. **BnF Blochet and Vajda notices** in Archives et manuscrits through Chrome ("chiffre", "écriture secrète",
   "caractères inconnus"). Then open Arabe 2718 and 3187 and the unread sheet of 1222 via openapi.bnf.fr.
6. **Algeria, 1836-1841.** Lead 4228: the cipher letters seized from Ḥamdān Khoja, which the French inquiry reported it
   could not break (ANOM GGA 1 H 1). Lead 4229: the Arabic cipher originals of ʿAbd al-Qādir's dispatches to Istanbul
   (BOA İrade Hariciye 11533). Two documented, contemporary, unread Arabic ciphers. ANOM IREL through Chrome. BOA
   needs Daniel to sign in, because its login has a CAPTCHA that only he may clear.
7. **BOA signed in** (same session as 6): Bingöl's DH.ŞFR 114-25 and 114-44 (key A.d. 1060), the Y.EE 176 Tahkik Heyeti
   telegrams, then HR.ŞFR by term.
8. **Spain through PARES in Chrome**, using the image route in memory. The Iberia Arabic sweep was curl-only. Look at ACA
   Cartas árabes (Nasrid, Mamluk and Hafsid letters to Aragon, 13th-15th c.) and Simancas Estado, Berbería and Moriscos
   (16th c.), searching for "cifra" with "árabe" or "arábigo".

### Tier 3: cheap literature checks

9. *Journal of Islamic Manuscripts* (2025), "Arabic Encrypted Texts: Bābur Shāh's Coded Qurʾān": read it for any other
   encrypted manuscript it names. The Bābur script is known, so the Qur'an itself is low value.
10. Decourdemanche, *Journal asiatique* 1899 (cipher of the Barbary Turks), on Gallica: still unopened.
11. Bingöl, *Cryptologia* 46 (2021) and 47 (2023), behind a paywall: check for BOA plates with no reading.

### Parked: blocked from outside

Leiden Or. 944, 6529, 6511 and 11.528 (images from another network). The Ismaili and Bohra fully enciphered books (IIS;
images not online). Vat. ar. 34 f. 288v. USJ 2/980 (vHMML Registered: Daniel's vHMML account opens it, so this one can
move into Tier 2). Iranian, Egyptian and Moroccan national archives (not reachable).

## Progress and corrections, 18 Dec 2026 (same day)

- **Item 3 closed: Laud Or. 139 is not online.** Digital Bodleian has two manifests: `bcc68154…` (ff. 1a, 1b-2a, 170a) and
  `eacd31dd…` (ff. 1v-2r). f. 101a is in neither. Lead 2893 stays blocked (no image requests).
- **Item 1 corrected: a contact-sheet screen of Geniza letters is not worth running.** The 26 Nov follow-up
  (`sweep_2026-11-26_geniza_image_screen`, "Follow-up") had already tried 303 letters: it caught the whole-page cipher
  T-S NS 70.1 but missed the short passages in ENA 4100.7b and T-S 13J18.19. I had missed that note. Tried today instead:
  a scan of all 33,581 `pgp-text` transcription files for characters outside Hebrew, Arabic and Latin. Coptic epact numerals
  inside running text occur only in T-S 13J18.19, which is known. Everything else is accounts, fractions or transliterated
  Ottoman. ENA 4100.7b and T-S NS 70.1 have no transcription. **The Geniza letter route stays open only at full resolution,
  leaf by leaf (about 22,000 images). That is too costly to run blind.**
- **Item 2 (Vienna) done:** all 6,131 Arabic papyri with images screened; no new ciphertext; one low lead (A. P. 06736, lead 11300). Was: `sweep_2026-12-18_onb_arabic_papyri`. ONB Alma SRU gives the Mellon-project records
  (about 15,000, German content descriptions). The IIIF image fetch runs one session per worker; the connection resets
  are idle-connection drops, so retry at once. Contact sheets of 6 papyri, calibrated on PERF 844.
- **Item 4 (Qalamos) done, first pass:** it opens in Chrome now. See `sweep_2026-12-18_qalamos`: 8 catalogue-only rows; one
  is digitised (Gotha A 2094, 1658, ff. 1v-2r, behind a Jena bot check that needs the user's click).
- **Item 5 dropped:** BnF Archives et manuscrits was swept in full on 30 Nov (`sweep_2026-11-30_bnf_oriental`), Blochet and
  Vajda notices included.

- **19 Dec: Qalamos second tier done** (235 records, no lead); **A. P. 06736 (lead 11300) tested:** lone letters, numeral
  signs and a Greek/Coptic magical name in one line, so magic, not cipher.
- **19 Dec: item 10 done, and it gave the best lead of this round.** Decourdemanche, *JA* sér. 9 t. 14 (1899) pp. 258-270,
  read on the Commons scan: the Barbary key is his "fourth system" (*tadmurī*), and pp. 268-269 describe a **1775 Algiers
  Regency report to the Porte whose annexes include a spy's order of battle of the Spanish forces written in tadmouri, with a
  line-for-line Turkish copy** (lead 11395). Location unknown: not in Fagnan 1893. See `lit_2026-12-19_decourdemanche1899`.
- **20 Dec: lead 11395 located in part.** BnF **Supplément turc 1328** (Decourdemanche's collection) holds the 1189/1775
  narrative and, on f. 53v, the Turkish list of the Spanish regiments and ships: the clear copy of the tadmouri state. Not
  digitised. Whether the tadmouri sheets are in it is not known. All 360 BnF records under Decourdemanche's name read: no other
  secret alphabet. Details in `lit_2026-12-19_decourdemanche1899`.
- **20 Dec, item 6 (lead 4228):** ANOM's online inventories do not itemise the seized Ḥamdān Khoja letters (only a personnel
  file, 1836-38); nothing from GGA 1 H is online. Stays blocked. Lead 4229 still waits on BOA sign-in.
- **20 Dec, item 8 (PARES):** curl gets 403 and Chrome 429 (IP rate limit, as on 28-29 Oct). Not run; retry another day,
  in Chrome only, a few queries per hour.
- **20 Dec, item 9 done:** D'Ottone 2025 (*JIM* 16, pp. 125-162) is paywalled; the abstract names only the Mashhad Bāburī
  Qur'an. The Hamburg "Manuscript of the Month" 58 piece is Bodleian Thurston 36, whose hidden message is English and read.
  No new lead.
- **20 Dec, Gotha A 2094 (lead 11301):** still behind the Jena proof-of-work page; curl and IIIF routes return the same page.
  Needs the user's click.
- **20 Dec, parallel search** (`sweep_2026-12-20_arabic_swarm`): five threads; leads 11389-11393 (all weak) and the
  overdue merge of the Örs Topkapı scroll (lead 11394). No new text-length ciphertext. Lead 4228 gets a second printed witness
  (*Revue africaine* 1856). The 1775 original is still unlocated; next place: BN d'Algérie "groupe 3190".

## Suggested order of work

Run 3 first (minutes). Then start 1 and 2 as two background screens, one agent each. While they run, do 4-8 in Chrome,
one portal at a time. 6 and 7 wait on Daniel's BOA sign-in. Each route gets its own `sweep_2026-12-..` folder with
`candidates.json`, and goes through `merge.py` and the vetting gate. Nothing goes into the catalogue by hand.
