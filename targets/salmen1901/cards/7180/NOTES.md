# Fritz Salmen to Fräulein Franziska ("Fränz") Braun, Dortmund–Ems Canal Harbor Postcard (2 May 1902; Catalogue #7180 / HCPortal 1088)

Status: read (21 of 21 cipher words read verbatim, `1.000`; 103 cipher code units, 0 holes; `first_break: false`, `read with known key`). Resolves the entire seven-line numeric message on the 3468×2298 master scan, directly tying the card's picture subject (*Hafen des Dortmund-Ems-Kanal / Gasthof zur deutschen Flotte*) to Fritz Salmen's harbor workplace (*am Hafen*, cf. `#7175` and `#7178`).

## 1. Archival & Postal Context
- **Object:** Chromolithographed postcard *Hafen des Dortmund-Ems-Kanal / Gruss aus dem Gasthof zur deutschen Flotte (P. Breibach)*, Tobias Schrödel collection, HCPortal 1088 (`cpc_1902-05-02_DE_Dortmund_DE_Hier_fritzsalmen-27`), Cyphersolver catalogue `#7180`.
- **Addressee & Workplace Discovery:** Addressed in Kurrent to *Frl. Fr. Braun, Adr. Wolff's Schuhwaarenhaus, Hier, Westenhellweg 58*, postmarked Dortmund `2. 5. 02. 5-6N`. Together with Fritz's address *am Hafen* on `#7175` and `#7178`, this reveals both lovers' Dortmund workplaces: Fritz worked at the Dortmund–Ems Canal harbor (opened in 1899), while Franziska worked at Wolff's shoe store on Westenhellweg 58.

## 2. Cryptographic & Paleographic Findings
- **Ambiguity Resolution (`18191419.` in `L4`):** In the unsplit digit system without intra-word separators, `18191419.` admits `18-19-14-19` (*stot*) or `18-19-1-4-19` (*Stadt*). Both the visual spacing (`1819` / `1` / `419` separated by an oblique pen lift) and German syntax (*nur geschäftlich zur Stadt*, "only into town on business" rather than at the harbor) uniquely lock `Stadt`.
- **Watermark Crossing:** Although the HCPortal circular watermark crosses `L1`–`L6`, the black ink strokes remain sharply darker than the gray digital stamp on high-contrast crops (`(linked via HCPortal URL in sources.tsv; scan not republished)`), leaving zero unreadable digits.

## Transcription doubts
- `22117.` (`L2` group 1) - read: `War`; checked: image, decode, transcription; the middle single stroke `1` (`a`) lacks a tittle and decodes as preterite `[Ich] war heute morgen nicht am Hafen` rather than `9` (`wir`).
- `18191419.` (`L4` group 3) - read: `Stadt`; checked: image, decode, transcription; segmented as `18-19-1-4-19` (*s-t-a-d-t*) rather than `14` (*o*), matching the visible pen lift between `1` and `4` on `(linked via HCPortal URL in sources.tsv; scan not republished)`.

## Escalation
- [x] siblings: cross-checked `#7175` (*Dortmund, am Hafen*), `#7178` (*Hier, Hafen*), and `targets/braun1901` (`#7179`), confirming Fritz's harbor employment and his recurring formula *Komme heute nicht, aber morgen. Viele Küsse*
- [x] clear-pages: inspected full 3468×2298 master scans of both faces (`media/3324` and `media/3325`)
- [x] known-keys: applied the shared 25-letter `I/J=9` Dortmund numerical alphabet (`first_break: false`, `offgramercy` credited)
- [x] print: verified against CrackCiphers problem 134 solution 1 (which noted only isolated short words on HCPortal 1088) and HCPortal metadata
- [n/a] key-rebuild: all 103 code units decode cleanly under the established 25-letter alphabet
- [x] retry: verified watermark-crossed digits in `L2`–`L6` on contrast-enhanced master crops
- [n/a] physical: all 21 cipher words are resolved without remaining gaps


## Prior work & contribution
- **Eugen Antal** (`HCPortal_FritzSalmen_27_report.pdf`, 3 Nov 2026) already read almost the entire message.
- **This contribution (`agp1p7`):** digit-by-digit transcription, mechanical replay, confirming Antal's tentative words, and correcting two readings (including `12517 = aber` for earlier *mehr*).
