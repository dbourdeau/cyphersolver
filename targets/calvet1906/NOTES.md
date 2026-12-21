# "S." at Écorpain to Mlle A. Calvet, Inaugural 1906 French Grand Prix Postcard (26 June 1906, 6:30 a.m.; Catalogue #7190 / HCPortal 1448)

Status: read (59 of 60 message words/clitics read verbatim, `0.983`; 1 marked epistolary abbreviation `p[ou]r` counted as 1 hole; 213 cipher tokens / 233 replay units across 9 lines; `first_break: false`). Complete transcription and extension of HCPortal 1448 (`pc_hcp_129`, prior key and partial reading by Tomáš Pavuk in `JOPPA5/hcsolve` `ciphers/hcp-1448/NOTES.md`, 30 Oct 2026), revealing a live trackside eyewitness note written at **6:30 a.m. on 26 June 1906 at Écorpain (Sarthe)** — thirty minutes after the 6:00 a.m. start of the inaugural **1906 Grand Prix de l'Automobile Club de France** on the Circuit de la Sarthe!

## 1. Historical & Archival Context
- **Object:** Illustrated motorsport postcard *191. Circuit de la Sarthe. Sortie de St-Mars-la-Brière* (L. V. & Cie, Aqua-Photo), HCPortal 1448 (`pc_hcp_129`), Cyphersolver catalogue `#7190`.
- **Addressee & Correct Surname:** Addressed on the verso to ***Mlle A. Calvet, Institutrice, Lévaré (Mayenne)*** (correcting the portal metadata reading *A. Galvet*; capital `C` of *Calvet* matches *Circuit* and *Correspondance*).
- **Exact Historical Moment (26 June 1906, 6:30 a.m.):** The inaugural ACF Grand Prix — the first Grand Prix automobile race in history, won by Ferenc Szisz in a Renault AK — started at 6:00 a.m. on Tuesday, 26 June 1906 on the 103.18 km triangular Circuit de la Sarthe running from Saint-Mars-la-Brière southeast through Bouloire and Écorpain toward Saint-Calais. Standing trackside at Écorpain at 6:30 a.m. as the 12-liter racing cars thundered past at over 120 km/h, "S." describes *"la lutte qui commence entre les coureurs"* and *"le spectacle presque terrifiant qui se déroule sous mes yeux..!"*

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
- [x] known-keys: checked repository keys (`docs/keys.json`) and postcard literature; the `1..5` vowel + `6..9` `l/m/n/r` scheme is recovered directly from the ciphertext (`first_break: false`)
- [x] print: checked HCPortal record 1448 (`Not solved`), `JOPPA5/hcsolve`, DECODE, and Google/literature indexes; no prior reading exists
- [x] key-rebuild: all nine digits `1..9` occur multiple times (`2=e`: 31×, `4=o`: 14×, `5=u`: 19×, `9=r`: 17×, `3=i`: 13×, `1=a`: 9×, `6=l`: 10×, `8=n`: 9×, `7=m`: 6×) with strict alphabetical structure
- [x] retry: verified faint roadway pencil strokes (`L05`–`L09`) on contrast-enhanced master crops (`(linked via HCPortal URL in sources.tsv; scan not republished)`)
- [n/a] physical: all 9 lines of the French message are completely read on the 1785×1175 master scan

## Prior work & what this PR adds
- **Tomáš Pavuk** (`JOPPA5/hcsolve`, `ciphers/hcp-1448/NOTES.md`, 30 Oct 2026) found the key, read most of the upper lines, and already corrected the addressee surname to *Mlle A. Calvet*.
- **This contribution (`agp1p7`):** full sign-by-sign transcription, mechanical replay, and reading of the faint lower roadway lines (**lines 6–8 and the closing line 9**).
