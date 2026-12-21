# Arabic-script ciphertext: five-thread parallel search (20 Dec 2026)

Run by a Claude Code session for Daniel Bourdeau, at his request to "swarm" the search for unknown historical Arabic-script
ciphertext after the 19-20 Dec round (`arabic_next_2026-12-18`, `lit_2026-12-19_decourdemanche1899`). Five research agents
ran in parallel, web search, fetch and curl only (no browser, no CAPTCHAs, no image requests, no contact with archives).
Each checked its finds against `leads.json`. The main session read the reports and checked the new rows itself before merging.

`candidates.json` holds **5 rows** (leads 11389-11393, all class C). The same merge also brought in the Örs Topkapı scroll row
of `sweep_2026-12-02_boa`, never merged before (lead 11394; target `targets/ors1964`).

## Threads and results

1. **The 1775 tadmouri original (lead 11395).** Not found. The Ottoman-side narratives were read in full and none mentions the
   spy, the Hebrew-script letter or a cipher list: Topkapı Hazine 1606 (Ahıskavî, *Tarihçe-yi Cezâyir*, Özdemir MA thesis,
   Marmara 2006); İSAM E 13960 (Hoca Mustafa Şemsi, ed. Gedik 2014); *Tibr al-masbūk* (Algiers ms. 1640); *Revue africaine* 8-9
   (1864-65). Grammont 1887 confirms O'Reilly's flagship was the *Velasco*, matching Decourdemanche's sample "El Velasco, 70".
   No post-Fagnan catalogue of the Algiers Turkish manuscripts found. New place to look: BN d'Algérie archive series
   **"groupe 3190"** (cited by Medjahdi & Abdaoui, *Herodotus' Journal* 9/4, 2025, for an Arabic account of the 1775 defeat,
   boîte 16, dossier 02, doc. 13). No trace of the spy in Spanish literature; the Simancas legajos on 1775 are inventoried only
   in El Kebir's unpublished Oran thesis (1979). The tadmurī alphabet has no other attestation found; it is **not** the Örs
   Topkapı alphabet (compared by eye 20 Dec: Örs uses zodiac and planet signs, tadmouri Hebrew/Aramaic-like forms).
2. **North Africa and the Ottoman-Arab world.** *Revue africaine* 1 (1856) pp. 124-129: the El Djem graffito in the
   Maghribi numeral cipher (lead 11389), and a printed witness that cipher letters seized about 1836 could not be read in
   Algiers (added to lead 4228). Exhausted, do not redo: all 20 volumes of Castries, *Sources inédites de l'histoire du Maroc*
   (no Arabic ciphertext; only European ciphers and Fasi numeral dates); all 107 volumes of *Revue africaine*; the
   archive.org runs of *Hespéris*, *Hespéris-Tamuda*, *Archives marocaines*, *Revue tunisienne*. Tazi 1983 notes that ʿAnūn
   wrote to al-Manṣūr in cipher during the 1600-01 London embassy (no shelfmark).
3. **Scholarship 2000-2026.** No new named unread item. The Örs 1964 scroll turned out to be unmerged (now lead 11394).
   Paywalled and still to read: Azizi & Azizi (*Cryptologia* 2011, 2013), Bingöl (*Cryptologia*; TTK book 2025), Kavousi
   Rakati 2019-20 on Qajar cryptography (may name Iranian National Archives cipher letters). D'Ottone 2025 names only the
   Mashhad Bāburī Qur'an.
4. **European archives.** One new row: BL IOR/R/15/1/10 ff. 66-70, a Persian letter "sent in cypher", Tehran to Bushire,
   21 Dec 1807, translation in the file (lead 11390). Also IOR/L/PWD/7/1167 "Cipher in use in Persian" (1891-92; a key file,
   not taken) and IOR/R/15/1/11 ff. 28v-29 (1809, probably French; not taken). Grepped with no cipher: Rieu's BM Persian,
   Turkish and Arabic-supplement catalogues, Ethé's India Office Persian; Pedani's Venice inventories; Torre do Tombo
   PT/TT/FRA/02.04/0090 (seen: an Arabic address, not cipher).
5. **Digitised collections.** Weak rows only: Bodleian MS. Turk. d. 8 f. 228b (lead 11391), Asiatic Society Kolkata Persian
   M 112a (lead 11392), Northwestern Falke 0233 (lead 11393). New route: the West African Arabic Manuscript Database API
   (`https://waamd.lib.berkeley.edu/api/manuscripts?query=<term>&page=N`, 76,174 records, curl, no login), 33 terms run.
   Printed catalogues grepped (archive.org OCR): Bankipore 1-26, Rampur, Salar Jung Persian I-V, Ivanow (Asiatic Society,
   Curzon), Edinburgh, Bombay, Bodleian Persian/Turkish I and III, Blumhardt.

## Blocked (not bypassed)

Qatar Digital Library (403 to curl; 520 and a stuck load in Chrome on 20 Dec), HathiTrust full-text (403), Encyclopaedia
Iranica (403), Chester Beatty, Fihrist, Cambridge Digital Library, Leiden, Endangered Archives (bot checks), Google Books
(429). PARES was left alone (IP rate limit the same day). One agent reported that some search-result pages carried embedded
instructions aimed at AI agents; they were ignored.

## Next

1. QDL in Chrome when it is up: does IOR/R/15/1/10 ff. 66-70 hold the Persian cipher original (lead 11390)?
2. A copy of *Revue africaine* 1 with Tissot's plate of the El Djem inscriptions (lead 11389).
3. Paywalled papers through a library: Azizi & Azizi, Bingöl, Kavousi Rakati.
4. BOA with a signed-in session (leads 4229, 11395, and the Örs scroll's TS.MA.e number).

Agent working files (reports and downloads) were in the session scratchpad and are not kept.
