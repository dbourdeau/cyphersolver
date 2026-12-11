# A postcard to Else Landmann, 13 June 1913

Writing as “Fliege,” the sender thanks Else for a letter and makes plans to meet on the sixteenth. The dateline gives the König-Georg-Stift. The municipal history of Glauchau and Saxony’s monument inventory place the home in the Rümpfwald. Only the end of the post office name, …AU, survives on the scan. The address says *hier* (local). The writer’s civil identity remains unknown. [Tobias Schrödel’s CPC 36, HCPortal 929](https://crypto.hcportal.eu/dashboard/cryptograms/929) · [Address-side scan](https://api.hcportal.eu/media/2848/cpc_1913-06-13_DE__DE_hier__adr.jpg) · [City of Glauchau](https://cms-glauchau.zv-kisa.de/de/ruempfwald-und-naturschutzgebiet.html) · [Saxon monument record](https://denkmalliste.denkmalpflege.sachsen.de/CardoMap/Denkmalliste_Report.aspx?HIDA_Nr=09241238).

[German text](reading.md) · [English translation](translation.md) · [Diplomatic groups](transcription.tsv) · [Literal expansions and chosen words](decryption.tsv).

Each digit represents one or more consonants. Vowels and j remain in clear. The key was fitted to the card’s repeated groups and German vocabulary. Slashes divide words. The group table numbers each slot within its physical line. Italics in the reading distinguish the dateline and the three clear insertions. The three initials count as one written group.

The proposed spellings re-encode in 99 of 100 cipher groups, including *grüßt* in the closing. The count treats *tz* in *besetzt* as one value of 0. The normalized spelling *Sonntag* fails at its last consonant. The literal *Sonntach* fits. At least 20 positions admit another German word if umlauts are folded. For example, *mir* and *wir* both fit 3i4, but *will ich mir meinen Reisekorb holen lassen* fixes the pronoun in context. The count measures compatibility with the key. [Key](key.tsv) · [Alternative words](alternatives.tsv).

## Transcription doubts

- L02W04 (line 2, word 4) - read: 1ei2, *dein*; checked: image, decode, transcription; the final e is cancelled, so the group has no e after the 2.
- L08W05 (line 8, word 5) - read: 5o221a8, literally *Sonntach* (normalized *Sonntag*); checked: image (by the independent reader, who compared the disputed signs on the scan), decode; the last digit is 8, not 9. Left unresolved: a dialect spelling, a playful spelling or a slip; Antal’s reading takes the loop as g and gives *Sonntag*. It is the one group of 100 that does not re-encode as a normalized word.
- L09W01 (line 9, word 1) - read: 9e8e, *gehe*; checked: image (seen again in the write-up pass: the struck group with 9e8e above it), decode; the writer entered it above a cancelled group compatible with *fahre* and the entry is read, not the cancelled group.
- L09W03 (line 9, word 3) - read: 5.9.3., *s. g. w.*; checked: image (the dotted initials 5.9.3. seen on the 3410-px scan in the write-up pass), decode; the three initials fit. Left unresolved: the expansion *so Gott will* is conjectural.
- L14W08 (line 14, word 8) - read: 94ü51, *grüßt*; checked: image (enlarged: one 5 followed by 1), decode (compare 9ü51, *küßt*, in L15W03).

The independent reader first transcribed the original without the proposed words, then compared disputed signs on the image. A dictionary fit and a software control on a mislabeled English corpus do not test the proposed German reading independently. The verification here applies the digit key to all 100 groups and checks the listed alternatives. Run `python3 verify.py` in this directory.

## Earlier readings

The card is also DECODE 3136. Searches for Landmann, Glauchau, the image stem, the portal ID and catalogue 5458 in the HCPortal public decipherment register, the collector’s catalogue, Schmeh’s sites and Cyphersolver did not locate a prior running text when they were made. On 11 Dec 2026, during the write-up and after this reading was made, the HCPortal AI Decipherment Register ([ai.hcportal.eu/register](https://ai.hcportal.eu/register/)) was found to list entry 2057: Eugen Antal with OpenAI GPT, extent Complete, submitted 10 Dec 2026, with a [report](https://ai.hcportal.eu/register/docs/HCPortal_929_report.pdf) that reads the whole card. It was not consulted for this reading. Both readings date from 10 Dec 2026 as far as the records show, so the order is not established. They agree on essentially every word and differ at *Sonntag* (Antal reads the loop as g, where the key here allows 8 = h or ch only) and at *grüßt*. HCPortal’s API record for the card gives the solution status Solved, the tag Shorthand and a link to Schrödel’s HistoCrypt 2021 paper, which is a survey of the collection and does not mention this card (read by the reviewer). [DECODE record](https://de-crypt.org/decrypt-web/RecordsView/3136) · [Collector’s catalogue](https://cryptopostcards.com/) · [HCPortal register](https://ai.hcportal.eu/register/).

## Write-up pass, 11 Dec 2026

- No crop of the card is published on the page: HCPortal states no reuse terms for its scans, which carry the portal watermark. The page links the scan instead.
- Checked against the 3410 x 2265 HCPortal original: the card layout, the clear dateline and address (*hier*, Else Landmann), the stamp date 13.6.13 and the clear insertions. The groups were not re-read sign by sign in this pass.

