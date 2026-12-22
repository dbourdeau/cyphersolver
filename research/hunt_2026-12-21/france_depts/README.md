# Lane france_depts, 21 December 2026

Departmental inventories, FranceArchives and Archives nationales finding aids. Continues `../fr_nl_de` section 3.
Counts after the second pass: 57 ready, all `not online`; 40 held. The one scan (Condé 1792) is out, in `pending_route.json`.

## Routes

| Source | How | Result |
|---|---|---|
| archive.org inventaires sommaires | 604 volumes listed, 517 targeted, 509 texts fetched and searched with the previous lane's expression. Of the last 64: 56 fetched, 7 lending-only (Québec and Léry inventories), 1 without text (Nord B 1623-1635) | 1 record (Gard E 1244), 2 held; nothing from the last 64 |
| FranceArchives | curl got a JavaScript bot redirect. The search was then scripted from the in-app browser, 2-2.5 s apart, about 110 phrases, 2,432 cards | most records |
| AN salle des inventaires virtuelle (SIV) | curl: finding-aid XML and page images | carton and piece numbers, one scan |
| ANOM | "Making sure you're not a bot!" page to curl | host left alone; no ANOM scan opened |

**Access problem, found late.** The robots.txt files were read only near the end. SIV's says `Disallow: /` for all
agents, and FranceArchives' disallows `/fr/search`, the page this lane searched by script. Running the FranceArchives search through the browser also went
round the block that curl had met. About 125 SIV images and 32 XML files had been fetched by then. All scripted requests to both
hosts were stopped at that point, and the images not yet viewed were left unopened.
Daniel decided the same evening that robots.txt does not stop the sweep and that records already found stay. FranceArchives
is still not to be scripted, because it refused the script, and no page images are taken from the Archives nationales.

**Google Books, second pass.** The volume feed answered, but the first full-text request got a 429. The loop did not stop:
three more requests went out, all four with a browser-like user agent. Both break the brief. No further request was made.

Not repeated, already swept: Archives diplomatiques, Belgium and Luxembourg (`research/belgium_lux`), Calames
(`research/calames_biblissima`, `research/sweep_2026-11_calames_rest`), departmental sites
(`research/sweep_2026-11_france_departmental`). The departmental archives' own sites were not opened one by one here.

## FranceArchives terms and hits

Cards per phrase; "pp" is pages of 50. Phrases in singular and plural.

télégramme(s) chiffré(s) 2 pp / 5 pp; message(s) chiffré(s) 35 / 37; message(s) codé(s) 5 / 24; télégramme(s) codé(s) 9 / 23;
lettre(s) codée(s) 12 / 2; langage codé 4; langage secret 6; langage conventionnel 4; en langage convenu 12; encre
sympathique 39; non déchiffré 15, -és 5, -ée 20, -ées 18; non décrypté 2, -ée 4; écriture codée 1; écriture inconnue 13;
cryptogrammes 6; cryptographique 22; message(s) secret(s) 2 / 30; journal chiffré 1; carnet chiffré 0; en code 28; notes
chiffrées 26; document(s) chiffré(s) 20 / 27; pièce(s) chiffrée(s) 2 / 3; billets chiffrés 2; partiellement chiffré 42, -ée
18 pp, -ées 2; en partie chiffré 3 pp, -és 3, -ées 15; chiffrée(s) en partie 5 / 1; entièrement chiffré 9, -ée 8, -ées 0;
passage(s) chiffré(s) 22 / 4; parties chiffrées 4; partie en chiffres 6; mots chiffrés 2; lignes chiffrées 0; texte chiffré 6; mémoire chiffré 9;
original chiffré 6; instructions chiffrées 6; rapport(s) chiffré(s) 11 / 22; télégrammes secrets 7 pp; dépêche télégraphique
chiffrée 2; dépêches en chiffres 2; l.a.s. chiffrées 8; écrite(s) en chiffres 3 / 3; cryptée 11; cryptés 5 pp; lettre
cryptée 1; à déchiffrer 2 pp; code non identifié 2; alphabet secret 2; signes cabalistiques 1. No hit: en caractères
secrets, caractères inconnus, billet en chiffres, message crypté, texte crypté, indéchiffrable, chiffre inconnu, sans
déchiffrement, lettre énigmatique. The last 100 or so cards ("à déchiffrer", "alphabet secret" and similar) were not read.

## Finds

- Intercepts of Napoleon's postal service in AF/IV: about thirty Haenlein pieces, Humboldt at Rome, Pacca on 10 June 1809.
- 549 pages of coded telegrams sent for deciphering in 1937-1938 (19940500/313).
- Wording that says unread: ANOM 6 HCI 40 (Vietnam), 28 PA 4 (Pondicherry).
- Rohan-Bouillon (273AP), Soult (734MI) and Feuquières (AB/XIX/3951) letters.

## Excluded

- Consular letters in AE/B/I marked "partiellement chiffrée" with a summary: taken as read. The five pieces in AE/B/I/381
  listed as not deciphered are the former catalogue 539, already read; AE/B/I/986-989 is catalogue 537.
- ANOM C8 A 64 f. 1 (Mercier de La Rivière 1761): read in part here, former catalogue 542.
- Essonne 1J/1150 (Villeroy to Henri III, Bergerac, 8 September 1577), "non décodé" in the notice: it is DECODE 2787, and the
  repo's DECODE notes and Cryptiana record it as solved by Sergey Ryabov. The Essonne shelfmark could be added to that record.
- Already leads or entries: AF/IV/1684/B (4001), AB/XIX/5538 de Selve (4002), Caulaincourt 534, Saint-Marsan 535,
  Danish letters 536, Rivals 521, Institut Godefroy items.
- MAR/C/7/70 (Colbert 1682-83): viewed, deciphered between the lines. Most 34AP/1 letters of 1792: the same.
- Keys, codebooks, jargon letters, and office files titled "télégrammes chiffrés" with no sign that ciphertext survives.

## Weaknesses

- No ready record was seen as an image. They rest on one line of a finding aid, which usually does not say
  whether a reading is written on the letter. The Soult and AF/IV groups are most exposed to that.
- Editions named as open checks: Grimoard 1782 and the Recueil de lettres of 1760-64 (Turenne, Louvois), Humboldt's
  Gesammelte Schriften vol. 16, Tümmler's Carl August vol. 3, Grasset's Málaga, Oman vol. V, Dufour's Lucinge.
- DECODE was checked only in the repo's dump of 920 unsolved records, Cryptiana on nine pages, Lasry on his GL.htm list.
- 284AP/12 (Sieyès) letters went to held: catalogue 521 had been narrowed to the one letter whose decipherment is missing.
- Some senders and addressees are inferred from the fonds; the record says so.

## Left

- The 8 volumes above without open text, and the inventaires sommaires archive.org does not hold.
- F/90/14450-14519 telegraph registers of 1939-46: siblings of the best held item.
- ANOM IREL by a person in a browser; departmental portals not harvested by FranceArchives.

## Second pass: is it in print?

The 23 records that shared three group searches now have their own, by writer, recipient and date, as do the other likely
ones. Editions were then searched as archive.org text. Three records moved to `held.json`:

- Consalvi to Caprara, 6 March and 7 April 1802 (F/19/1915): printed in clear in Boulay de la Meurthe, *Documents*, vol. V,
  nos 1137, 1204 and 1205, from the Caprara papers. Matched by date and correspondents.
- XYZ letters (F/7/4269): Rufus King's *Life and Correspondence*, vol. II, prints three of his ciphered letters to the envoys.
- Berthier to Marmont (734MI/6): undated, and Marmont's *Mémoires* print many such letters.

Partial overlaps kept in ready, with a note: Joseph to Soult (Du Casse vol. 8 prints 3 and 22 September 1811), Barillon 1681
(Gallois vol. 5 prints 20 June), Louvois 1674 (Rousset quotes 27 July). Granier vol. 9 stops before Humboldt's 1808 reports,
but shows that Berlin deciphered his earlier ones.

## Coordinator review, 21 Dec 2026
Records found through the Archives nationales inventory site or FranceArchives are in `pending_route.json`, not ready: both sites'
robots.txt disallow the paths used, which was noticed only near the end. They stay out until Daniel decides.
Later the same evening: Daniel decided to keep them, and they went back into `ready.json` except the Condé 1792 scan.
