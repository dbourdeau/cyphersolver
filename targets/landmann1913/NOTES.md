# A postcard to Else Landmann, 13 June 1913

Writing as “Fliege,” the sender thanks Else for a letter and makes plans to meet on the sixteenth. The dateline gives the König-Georg-Stift. The municipal history of Glauchau and Saxony’s monument inventory place the home in the Rümpfwald. Only the end of the post office name, …AU, survives on the scan. The address says *hier* (local). The writer’s civil identity remains unknown. [Tobias Schrödel’s CPC 36, HCPortal 929](https://crypto.hcportal.eu/dashboard/cryptograms/929) · [Address-side scan](https://api.hcportal.eu/media/2848/cpc_1913-06-13_DE__DE_hier__adr.jpg) · [City of Glauchau](https://cms-glauchau.zv-kisa.de/de/ruempfwald-und-naturschutzgebiet.html) · [Saxon monument record](https://denkmalliste.denkmalpflege.sachsen.de/CardoMap/Denkmalliste_Report.aspx?HIDA_Nr=09241238).

[German text](reading.md) · [English translation](translation.md) · [Diplomatic groups](transcription.tsv) · [Literal expansions and chosen words](decryption.tsv).

Each digit represents one or more consonants. Vowels and j remain in clear. The key was fitted to the card’s repeated groups and German vocabulary. Slashes divide words. The group table numbers each slot within its physical line. Italics in the reading distinguish the dateline and the three clear insertions. The three initials count as one written group.

The proposed spellings re-encode in 99 of 100 cipher groups, including *grüßt* in the closing. The count treats *tz* in *besetzt* as one value of 0. The normalized spelling *Sonntag* fails at its last consonant. The literal *Sonntach* fits. At least 20 positions admit another German word if umlauts are folded. For example, *mir* and *wir* both fit 3i4, but *will ich mir meinen Reisekorb holen lassen* fixes the pronoun in context. The count measures compatibility with the key. [Key](key.tsv) · [Alternative words](alternatives.tsv).

## Transcription doubts

- L02W04. The cancelled final e leaves 1ei2, *dein*.
- L08W05. The last digit is 8. A dialect spelling, a playful spelling or a slip could account for *Sonntach*.
- L09W01. Above a cancelled group compatible with *fahre*, the writer entered 9e8e, *gehe*.
- L09W03. The three initials fit *s. g. w.* Their expansion *so Gott will* is conjectural.
- L14W08. Enlarging the image shows one 5 followed by 1. This yields *grüßt*. Compare 9ü51 in the following line.

The independent reader first transcribed the original without the proposed words, then compared disputed signs on the image. A dictionary fit and a software control on a mislabeled English corpus do not test the proposed German reading independently. The verification here applies the digit key to all 100 groups and checks the listed alternatives. Run `python3 verify.py` in this directory.

## Earlier readings

The card is also DECODE 3136. Searches for Landmann, Glauchau, the image stem, the portal ID and catalogue 5458 in the HCPortal public decipherment register, the collector’s catalogue, Schmeh’s sites and Cyphersolver did not locate a prior running text. HCPortal lists the card as unsolved. [DECODE record](https://de-crypt.org/decrypt-web/RecordsView/3136) · [Collector’s catalogue](https://cryptopostcards.com/) · [HCPortal register](https://ai.hcportal.eu/register/).
