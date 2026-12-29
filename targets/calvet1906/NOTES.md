# "S." at Écorpain to Mlle A. Calvet, Circuit de la Sarthe Postcard (26 June 1906, 6:30 a.m.; Catalogue #7190 / HCPortal 1448)

Status: no write-up (solved by others first: Tomáš Pavuk's reading in JOPPA5/hcsolve, found after this reading through PR review #2850; kuehnast1899 and perwich1670 precedent, decided in review round 19). Reading: read (59 of 60 message words/clitics read verbatim, `0.983`; 1 marked epistolary abbreviation `p[ou]r` counted as 1 hole; 213 cipher tokens / 233 replay units across 9 lines; `first_break: false`). Complete transcription and extension of HCPortal 1448 (`pc_hcp_129`), read with the key and partial reading of Tomáš Pavuk in `JOPPA5/hcsolve` `ciphers/hcp-1448/NOTES.md` (30 Oct 2026): a note headed in clear *Écorpain - 6 H 1/2 matin - 26 juin 06.* on a *Circuit de la Sarthe* postcard.

## 1. Historical & Archival Context
- **Object:** Illustrated motorsport postcard *191. Circuit de la Sarthe. Sortie de St-Mars-la-Brière* (L. V. & Cie, Aqua-Photo), HCPortal 1448 (`pc_hcp_129`), Cyphersolver catalogue `#7190`.
- **Addressee & Correct Surname:** Addressed on the verso to ***Mlle A. Calvet, Institutrice, Lévaré (Mayenne)*** (correcting the portal metadata reading *A. Galvet*; capital `C` of *Calvet* matches *Circuit* and *Correspondance*).
- **Date and place (from the card):** the clear header reads *Écorpain - 6 H 1/2 matin - 26 juin 06.*, and the printed caption is *191. Circuit de la Sarthe. Sortie de St-Mars-la-Brière*. "S." describes *"la lutte qui commence entre les coureurs"* and *"le spectacle presque terrifiant qui se déroule sous mes yeux..!"*. That this is the first ACF Grand Prix (26-27 June 1906, Circuit de la Sarthe) and the course passing Écorpain are not from a source the folder cites (not checked).

## 2. Cryptographic System & Auxiliary Monogram Emblem
1. **Nine-Digit Vowel-and-Sonorant Cipher (`1..9`):**
   - Digits `1` through `5` encode the five French vowels in alphabetical order: `1 = a` (including `à`), `2 = e` (`é`, `ê`), `3 = i`, `4 = o` (`ô`), `5 = u`.
   - Digits `6` through `9` encode the four primary liquid/nasal/vibrant consonants in alphabetical order: `6 = l`, `7 = m`, `8 = n`, `9 = r`.
   - All remaining French consonants (`b, c, ç, d, f, g, h, j, p, q, s, t, v, x, y`) stand unenciphered in cursive lowercase/uppercase. In `L01`, `p9` represents the standard French epistolary abbreviation *p[ou]r* ("for/in").
2. **Private Monogram / Talismanic Sign Row & Kiss Circle:**
   - In `L06`, the writer says *"J'ai mis là un bon baiser pour vous"* ("I placed a good kiss right there for you"), referring to the penciled kiss-circle and flourishes drawn in the left correspondence panel on the verso (`(linked via HCPortal URL in sources.tsv; scan not republished)`).
   - Across both the racecar's hood on the recto and the central divider on the verso, the sender also inscribed a decorative 9-glyph private emblem (`F C Ħ b θ π F ☥`-like signs, plus one sign below *Lévaré*) separate from the 9-line French message.

## Transcription doubts
- `9` vs `s` (looped sign across L01–L09, e.g. `p9` = *p[ou]r*, `c459259s` = *coureurs*, `38t292ss2` = *intéressé*) - read: `9 = r` with `s` plain (Tomáš Pavuk `hcp-1448` reads the looped sign as `9 = s` with `r` plain); checked: image, decode, Pavuk `hcp-1448`; evidence for `9 = r` / plain `s`: `9` follows `6=l, 7=m, 8=n` in strict alphabetical order (`l, m, n, r`), and the unenciphered cursive `s` matches clear `s` in the card's address.
- `p9` (`L01` group 9) - read: `p[ou]r`; checked: image, decode, transcription; written compactly above the church spire right of `38t292ss2` (*intéressé*) as standard French epistolary shorthand `pr` (*pour*) with `9 = r`.
- `73s` (`L06` group 2) - read: `mis`; checked: image, decode, transcription; written on the dark roadway shadow after `J'13` (*J'ai*), matching `7 = m`, `3 = i`, `s = s` (*J'ai mis là un bon baiser pour vous*).

## Escalation
- [x] siblings: searched HCPortal and `catalogue.json` for other postcards to *Calvet* / *Galvet* or from *Écorpain* / *Lévaré*; none currently catalogued
- [x] clear-pages: inspected full 1785×1175 master scans (`pc_hcp_129_pic.JPG` and `pc_hcp_129_adr.JPG`); header *Écorpain - 6 H 1/2 matin - 26 juin 06.* and address are in clear
- [x] known-keys: key as in Pavuk's notes; confirmed by replay (`first_break: false`)
- [x] print: Pavuk, JOPPA5/hcsolve ciphers/hcp-1448/NOTES.md (30 Oct 2026): key and most of lines 1-5 and 9
- [x] key-rebuild: all nine digits `1..9` occur multiple times (`2=e`: 31×, `4=o`: 14×, `5=u`: 19×, `9=r`: 17×, `3=i`: 13×, `1=a`: 9×, `6=l`: 10×, `8=n`: 9×, `7=m`: 6×) with strict alphabetical structure
- [x] retry: verified faint roadway pencil strokes (`L05`–`L09`) on contrast-enhanced master crops (`(linked via HCPortal URL in sources.tsv; scan not republished)`)
- [n/a] physical: all 9 lines of the French message are completely read on the 1785×1175 master scan

## Prior work & what this PR adds
- **Tomáš Pavuk** (`JOPPA5/hcsolve`, `ciphers/hcp-1448/NOTES.md`, 30 Oct 2026) found the key, read most of the upper lines, and already corrected the addressee surname to *Mlle A. Calvet*.
- **This contribution (`agp1p7`):** full sign-by-sign transcription, mechanical replay, and reading of the faint lower roadway lines (**lines 6–8 and the closing line 9**).

## Independent verification (29 December 2026)

Jakub Frąckiewicz with Gemini (Antigravity) performed an independent blind transcription and verification of `pc_hcp_129` from the unresized 1785×1175 master scan (`pc_hcp_129_pic.JPG`) and address face (`pc_hcp_129_adr-large.jpg`) before opening `transcription.txt` or `reading.md`, and re-ran `python replay.py`.

- **Key and overall reading confirmed:** The alphabetical nine-digit vowel-and-sonorant cipher (`1..5 = a, e, i, o, u`; `6..9 = l, m, n, r`; remaining consonants clear) and all nine lines of the French message are confirmed directly on the master scan, including the faint lower roadway lines `L05`–`L08` (*yeux..!*, *J'ai mis là un bon baiser pour vous.*, *Lettre suit. J'ai*, *reçu votre lettre - Merci!*, plus a small `.S.` beneath the front wheel) and the verso address *Mlle A. Calvet, Institutrice, Lévaré (Mayenne)*. `python replay.py` reproduces all nine decoded lines verbatim.
- **Proposed palaeographic refinements (existing files left intact for maintainer review):**
  1. **`L01` group 9 (`p9` → `p19` = *par*):** At full 1785×1175 resolution right of the church spire and comma after `38t292ss2,` (*intéressé,*), the group clearly consists of **three** characters **`p 1 9`** (the vertical `1` matches `1` in `61` = *la* immediately to its right), decoding verbatim to **`par`** (*"bien intéressé, par la lutte"*, idiomatic French with no epistolary abbreviation needed and 0 holes).
  2. **`L08` final word (`M29c3!`):** On the contrast-enhanced master crop, the initial character shows a crossed-stem European `7` (`m`) or `M` written over `7`, reading *Merci!* in either case.

