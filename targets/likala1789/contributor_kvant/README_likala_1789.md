# King Gustav III to Duke Karl — Camp at Likala (6 July 1789) & Autograph Cipher Promemoria
**Archive:** Riksarkivet (Sweden), *Kungliga arkiv – Hertig Karl d.y.*, `SE/RA/710003/03/010/K 368` (`A0073763`, images `00322–00327`, fols. `316–321`, Public Domain Mark)  
**IIIF Links:**
- Ex. 1 (pencil-segmented): `https://lbiiif.riksarkivet.se/arkis!A0073763_00322/full/max/0/default.jpg` & `_00323`
- Contemporary decipherment sheet (`bl. 318`): `_00324`
- Gustav III's Cipher *Promemoria* (`bl. 319`): `_00325`
- Ex. 2 (unsegmented duplicate): `_00326` & `_00327`
**Prior catalogue check:** 0 hits in DECODE and 0 hits in Cyphersolver (`A0073763`, `K 368`, `Likala`).  
**Credit:** Viktor Kvant (`@Precatio`, *Arcana regni* / *Chifferverkstad*)  
**Tools:** Exact digit-by-digit cross-check between duplicate originals Ex. 1 and Ex. 2 (`0` disagreements over all 1,080 visible digits; 1 digit `46?` in binding gutter on both copies), local Python analysis, AI vision/text assistance verified against Riksarkivet IIIF images.

## 1. Historical & Cryptographic Significance
Written at *Lägret vid Likala den 6 Juli 1789* during the Russo-Swedish War (weeks before the First Battle of Svensksund) and signed personally by **Gustav III** (*Gustaf*), this duplicate field apostille to **Duke Karl** (commander of the fleet) is accompanied by two remarkable archival artifacts:
1. **Gustav III's Cipher *Promemoria* (`bl. 319`):** Explicitly specifies a **prefix-free self-synchronizing code** with null digits `3`, `7`, `37`, `73` (*"Numrorne 3 och 7 äro blinde..."*) AND formulates a remarkably modern **crib-protection rule** warning never to begin or end an enciphered span with a word predictable from the adjacent *en clair* text!
2. **Zero nulls inserted in field haste:** Although no valid code begins with `3`, `7`, or `5` (291 3-digit codes starting in `[1,2,4,6,8,9]` + 52 4-digit `0xxx` codes = **343 codes, 154 unique, 1,081 digits** across 8 cipher blocks `C1–C8`), the hurried field secretary at Likala inserted **zero** blind digits.
3. **Correction of a 237-year-old scribal misreading (`bl. 318`, Block `C2`):** Duke Karl's clerk first wrote and crossed out *"i lictet hamnar en någre"* and replaced it with the ghost place-name ***"i Simva hamn en"***. The code sequence `125/466/231/614/974/233` (`i` + `si` + `el` + `fva` + `hamn` + `en`, cf. `974 = hamn` in `Fredrics-hamn` in `C1`) proves Gustav III actually wrote **`i sielfva hamnen`** ("in the harbor itself").

## 2. Complete Reading & English Translation (All 8 Cipher Blocks `C1–C8`)
- **Word count across all 8 enciphered blocks (`C1–C8`):** `142 / 142` words (`100.0%` read via contemporary decipherment sheet `bl. 318`, with `i sielfva hamnen` corrected by code analysis; `0` holes).
- **Block-by-block English translation (ciphered spans in bold, surrounding plaintext in regular type):**
  - **K0 + C1:** *Apostille. Camp at Likala, 6 July 1789.* According to all intelligence we have of the enemy, his archipelago fleet is considerable, numbering 145 sail with galleys, xebecs, etc.; and as it does not appear in these waters, though the vanguard of the Archipelago Fleet blockades **Fredrikshamn, it is believed that it has followed the Livonian coast;**
  - **K1 + C2:** And as letters from Warsaw report that the Prince of Nassau's project is with this fleet **to make a landing in the archipelago behind Helsingfors; and the care the enemy has taken to occupy Porkkala, where 2 ships of the line, 2 frigates, and some xebecs have not only stationed themselves, but as a report has just arrived from there, also disembarked in the harbor itself [clerk misread: *Simva hamn*] some troops to throw up entrenchments there,**
  - **K2 + C3:** which however has not been carried out, since the **though quite insufficient troops** stationed by Me on the seashore **have deterred them, these reports appear to confirm the enemy's projects. This would be most dangerous both for Finland and for the Army;**
  - **K3 + C4 + K4 + C5:** And I think it right to inform Your Royal Highness urgently hereof, so that in case the enemy's capital ships do not leave Porkkala when Your Royal Highness appears with the fleet between Hangöudd and Dagö, Your Royal Highness **will immediately advance further to protect our coasts and** free our transports from Barösund, **without which the army runs the risk of starving to death.**
  - **K5 + C6 + K6 + C7:** Before so vital a consideration everything must give way, and it is therefore Our Will that Your Royal Highness, if he does not immediately see the enemy's fleet withdraw from the Gulf upon Our fleet's approach, immediately sails in **and takes station between Reval and Sveaborg, while detachments are sent into Porkkala fjord between Porkkala and Barösund in order to seize the ships of the line lying there, and** prevent the enemy's **Archipelago Fleet from taking us in the rear by a landing.**
  - **K7 + C8 + K8:** The Grand Fleet at Kronstadt is not yet out, according to all reports; a very violent contagious sickness has caused this delay. Meanwhile I sent Adjutant General Baron Rayalin yesterday to Porkkala with orders to try, according to the project Your Royal Highness gave Me, with that part of the Archipelago Fleet between Åland, Åbo, and Barösund, to dislodge the enemy, **though this seems difficult while ships of the line are stationed at Porkkala.** I have now received the Danish Court's assurance that whatever Russia may say, it will remain inactive. This is sent in duplicate, one copy to Hangö and the other via Stockholm to Karlskrona. *Ut in litteris. Gustaf.*

## 3. Companion Files
- `apostille_1789-07-06.tsv` — complete block-by-block transcription of all 8 cipher blocks (`343` codes, `1,081` digits) cross-checked across Ex. 1 & Ex. 2 + plaintext + period decipherment.
- `promemoria_319.txt` — diplomatic transcription of Gustav III's cipher *Promemoria* (`bl. 319`).
- `tolkning_318.txt` — diplomatic transcription of the contemporary decipherment sheet (`bl. 318`).
