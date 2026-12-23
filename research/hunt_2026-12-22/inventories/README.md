# Lane inventories, hunt of 22 Dec 2026

42 records ready, all "not online"; no scans. 37 held. Every ready record rests on a catalogue description.
Second reading of 22 December 2026: 54 checked, 19 kept as written, 23 corrected, 12 moved to `held.json` (`verified.json`). The counts of finds below are from before it.
`sources.json` lists by archive.org id the 1,336 texts searched, the 37 not obtained and the 414 journal volumes not read.

## Routes
| Source | Route | Result |
|---|---|---|
| archive.org OCR texts, 1,336 volumes | `/download/<id>/<id>_djvu.txt`, one request every 2-3 s per process, two processes; no refusal by the host | almost all of the finds |
| Letters and Papers of Henry VIII, 51 volumes | texts already on disk | 397 passages read, 2 ready |
| HMC reports, 389 ids; 210 already cited in the project, about 55 of the other 57 read | archive.org | 7 ready |
| Saxony, archiv.sachsen.de | portal search by curl | 1 held |
| Thüringen, archive-in-thueringen.de | portal search by curl, first result page only | 2 held |
| BL catalogue, searcharchives.bl.uk, 7 records | curl | 2 ready (Sloane 1519) |

The texts were searched by one multilingual pattern, then again with a second list of wordings; every passage was read except those named
under "Left". Passages by word (one can count twice): cipher/cypher 803, Chiffer/chiffriert/Ziffer(n)schrift 479, chiffre/chiffré 466,
cifra/cifrado 348, szyfr/šifra 103, rejtjel/titkos 41, Geheimschrift 19, cijfer 18. Bad OCR will have hidden some.

HMC volumes read: Bath 1-3, Carlisle, Cowper 1-3, Townshend, Montagu of Beaulieu, Leyborne-Popham, Buccleuch 2, Egmont 1, Verulam,
De L'Isle 1-2, Downshire 5, Dartmouth 1-3, House of Lords 1678-1702 and new series 6, 10th Report App. I, Somerset, Athole,
Abergavenny/Braye, Leeds, Beaufort, Buckinghamshire/Lindsey/Round, Frankland-Russell-Astley, Portland 5 and 7, Fortescue 5,
Hastings 2 and 4, Stopford-Sackville 1, Westmorland, Roxburghe, Gawdy, Ashburnham, Wells, Southampton/King's Lynn, Salisbury 3, 4 and
two others, 14th Report VI, 12th Report III, Johnson.

**Saxony, hits:** chiffriertes/-em 26, chiffrieren 3, Chiffern 1, Chiffrierung 1, Dechiffrierung 1, dechiffrierte 6, verschlüsselt- 9,
Geheimschriften 23, Geheimzeichen 2, Entzifferung 3, "in Ziffern geschrieben" 2, "Ziffer Schreiben" 7, "en chiffre" 1, chiffré 56, codiert 5,
Geheimsprache 1, "geheime Schrift" 2,243 (2,197 listed, noise), "unbekannte Schrift" 12, "aufgefangene Briefe" 15. None: chiffrirt-,
Ziffernschrift, Zifferschrift, Zahlenschrift, Kryptogramm, unentziffert, Zifferbrief, cifra, Chiffretelegramm(e), Geheimcode, kodiert.

**Thüringen, hits:** chiffriert- 11, Chiffre/n 18, Chiffrierung/Dechiffrierung 3, verschlüsselt- 23, entschlüsselt 9, Geheimschrift/en 26,
Kryptogramm 3, Kryptographie 2, Entzifferung 9, kodiert 6, codiert(e) 17, Cifra 4, in/mit Ziffern 15, in Chiffre(n) 18, geheime(r) Schrift 19,
nicht entziffert 8, nicht aufgelöst 12, unbekannter Schrift 19, aufgefangene Briefe 3. None: chiffrirt-, Chiffern, Chiffer, dechiffriert-,
Ziffernschrift, Zifferschrift, Zahlenschrift, Geheimzeichen, Geheimtinte, Geheimcode, unentziffert, Zahlencode, Chiffretelegramm(e),
Geheimsprache, Kassiber, in Chiffern, en chiffre.

Hungarian, Transylvanian and Czech printed inventories on archive.org were read: nothing new. Their portals were covered by earlier sweeps.

## Finds
- Madrid, Biblioteca Nacional (Inventario general I-XIII): 16 records, 1530-1687; Mss/783 alone has Alba, Guzmán de Silva, Juan and Diego de Zúñiga and Gandía.
- British Library: Portuguese dispatches of 1786-1801 (Add MS 32300, 3), Maximilian I 1508, Lorenzo de' Medici 1518, Charles V 1529, Isunza 1576, Châteauneuf 1585, Charles I 1643, letters to Rupert 1645, Oran 1658.
- Florence, Carte Strozziane: 5 records. Ferrara, Ariostea: 2.
- Peiresc circle at Carpentras: 4. The catalogue calls the cipher "caractères conventionnels".
- Lille 1519 and 1589; Karlsruhe 1754; Lisbon 1647 and 1759-62.

## Corrections to existing entries (for the coordinator; nothing changed here)
- **LP Henry VIII, "undeciphered"** (checked; entries in `catalogue_corrections.json`). The Notice to the Reader of vol. II (part I, p. cclxxxvii) says letters marked "Cipher undeciphered" were undeciphered until the Calendar was made, "but they are so now, and are printed at full length". Only "not decipherable" or "key not found" is open. Entries that rest on the LP word alone need a second look.
- **Harley MS 4547 (Portuguese):** f. 299, undated, 4½ pages, all in cipher, "não chegou a decifrar-se", is missing from the existing entry, which has f. 258 only.
- **Ready record BNE Mss/991 (Charles V, 21 April 1530):** Gachard also describes this letter ("presque entièrement chiffrée").
- **BnF Espagnol 183** (Morel-Fatio; Pimentel to Fuentes 1595, ff. 95, 97; Feria 30 Dec 1593, f. 185; Segura to the Constable 8 Aug 1596, f. 196) is the volume behind the held "Recueil" item.
- **Gayangos leaves out decipherments** that the BM Catalogue of Additions gives (Add MS 20566, Prince Pio, was dropped for this). Check both. The Oran and Isunza records rest on Gayangos.
- **Wording gap:** earlier French lanes did not search "caractères conventionnels" or "de convention".

Key leads: Peiresc, Carpentras Ms 1781 f. 425 and Ms 1816 ff. 387-389, BnF NAF 5170; the Latin cipher in Le Glay (Cryptiana, 20 March 2026) for Add MS 21521; Cardinal Salviati's five key sheets in the Carte Strozziane.

## Excluded
- "Carny" to "Elderley", 23 March 1718: read, and printed in clear in Stuart Papers VI, pp. 182-183 (key and reading in `held.json`).
- Deciphered or key with the letter: Hannart 1536, Marillac 1539, Spinelly 1516, Trent 1516, Stile 1516; Prince Pio (Add MS 20566); Vargas Mexía 1578-80 (four keys public); Frederick II to Andrié 1743 (Add MS 22536 f. 153); Rákóczi-Bercsényi (Thaly); Poitiers 188; Dijon 1448; Reims vowel ciphers; Add MS 21483 ff. 1-8 (key to the names); Zabala 1716.
- Ferdinand I to Verancsics and Zay, 1554-57, cipher letters in Budapest: Szalay's edition prints the cipher passages read, and the embassy key is in print.
- BL Add MS 18981-18983 (Rupert): already covered (8839-8841, targets/rupert, rupert1645).
- Known in the project: Bolingbroke 1724, Prior/Manchester, Brisbane, Godolphin, Proger/Powis, Downshire 1614, Salisbury IV Feb 1594, Egmont 1647; BNE Mss/2408-2415, 2043, 994, 18428; Espagnol 318 nos. 5, 92-95; Gualterio, Theimseke, Marnix, Guzmán de Silva 1570-72 and the other Gayangos items of the 12 Dec sweeps; Barberini-Filonardi 1637 (Carpentras 437).
- Not cipher, or no letter: Rouen mm 54, Strasbourg 1853, St Helena 1816-17, a Dutch love poem, Strype's and Ashmole's shorthand.

## Seen but not entered
- Harley 285, 287, 288 and the Cotton volumes of 1802: calendared in State Papers Foreign or LP; not checked one by one.
- Bossuet 1698 (Add MS 23101, 23202), printed correspondence. Ferruccio's last letter 1530 (Add MS 31022/31023), probably printed. HMC Salisbury III no. 812.
- Florence BNCF, "Pratica tenuta da Niccolò Capponi ... in cifre"; Bologna, "Varie scritture in cifra"; Auch ms 32, "caractères inconnus"; Isère, intercepted letter 1799-1800, "caractères mystérieux" (register entry only); Lyon 602 (Delessert 1793); Caen ms 257, 16 pieces on cryptography; Cherbourg, "manuscrit cryptographique". No single dated letter, or doubtful as cipher.
- Correia de Lacerda 1673; Jerónimo de la Torre 1638; Stouppe-Tarente (a lead already).
- Gayangos III, siblings of letters with decipherments: Philip II to Savoy 1557 (Add MS 28264 f. 13), Salazar 1582-95 (Add MS 28415), Fuente 21 May 1666 (Egerton 2050 f. 282, inside catalogue 1324).

## Blocks
- archive.nrw.de: bot check (Anubis), stopped. bne.es: Cloudflare, stopped.
- Saxony-Anhalt portal and invenio (Bundesarchiv): connection reset. Hamburg: the host name did not resolve. IRHT ARCA: search address 404.
- web.archive.org: closed by the coordinator; this lane sent it no request.
- robots.txt: archiv.sachsen.de bars only a crawler of its own name; archive-in-thueringen.de has none. Not read for searcharchives.bl.uk.

## Left
- **Needed web.archive.org:** Miscellanea medicea III (451-730) and Francesco I vol. III (filze 731-764), see `research/hunt_2026-12-21/italy/README.md`, end, nos. 1-2; Genoa inventories 32, 34, 31, 42, 10, 33, 40 (same list, no. 3); the other selected state-archive PDFs for Genoa, Cremona, Pavia and Piacenza.
- **archive.org, not obtained:** the 37 ids in `sources.json` (lending-only 401/403, missing 404, server error 500), among them HMC De L'Isle III (`reportonmanuscri0003unse`). The 500s are worth one retry.
- **archive.org, journals not read:** 414 volumes, ids in `sources.json` (Revista de archivos 89, Archives des missions 85, Anzeiger für schweizerische Geschichte 76, Boletín RAH 46, Quellen und Forschungen 45, CRH 41, MIÖG 32).
- **archive.org, series set aside by title, ids not kept here:** Archivio storico italiano (483 volumes), Colección de documentos inéditos (370; vols 54, 97, 102 looked at), Notices et extraits (96), general German results (536), Swedish (62), Bulletins of the Commission royale (4). About 600 further ids were duplicate copies and about 250 off topic.
- **Passages not read:** `campaigninvirgin02` (35) and `bub_gb_fwTLxwiOmAEC` (42, a treatise on ciphers), both off topic.
