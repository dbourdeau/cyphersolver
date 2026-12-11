# Pepouš to Anna Tichá, 28 February 1903

Pepouš asks Anna to write back, wishes their lives might be as harmonious as those of the two pictured musicians, and puts the opening of a Czech song on their music stand. The address identifies Anna as a teacher in Žirovnice near Počátky. Žirovnice is the destination. The dispatch office is illegible. [HCPortal 1564, pc_hcp_245](https://crypto.hcportal.eu/dashboard/cryptograms/1564) · [Picture side](https://api.hcportal.eu/media/4752/pc_hcp_245_pic.JPG) · [Address side](https://api.hcportal.eu/media/4753/pc_hcp_245_adr.JPG).

[Czech text](reading.md) · [English translation](translation.md) · [Physical lines](transcription.tsv) · [Literal output](decryption.tsv) · [Editorial words](words.tsv).

## Published key and earlier work

On 19 October 2026 Eugen Antal published 21 ordinary sign assignments for card 460 and proposed CH for marked r. These values read the present card. Maxim Egorov’s Cipher Atelier had already examined the first four groups on this exact card. On 28 October the project listed 245 among the cards planned by Antal’s team. Its published reading index has no entry for 245. A search on 11 December 2026 of the HCPortal AI register (2,055 rows) for pc_hcp_245 and record 1564 found no submission. The portal entry itself says “Not solved.” These checks leave open the possibility of a private or unindexed reading. [Antal’s table, p. 3](https://ai.hcportal.eu/register/docs/HCPortal_460_report.pdf) · [Cipher Atelier’s examination](https://github.com/Cipher-Atelier/anna-ticha-cipher-postcards/blob/0b1a1dac23e846e0259d06d7e38a5894f0e0e8f9/research-updates/2026-10-13-local-corpus/packages/feature245246/Reader.txt) · [Planned cards](https://github.com/Cipher-Atelier/anna-ticha-cipher-postcards/blob/main/research-updates/2026-10-28-hcportal-register/coordination.md) · [Published index](https://github.com/Cipher-Atelier/anna-ticha-cipher-postcards/blob/main/research-updates/2026-10-28-hcportal-register/register.md) · [HCPortal register](https://ai.hcportal.eu/register/).

The song predates the card. Karel Jaromír Erben printed a Beroun-region version in 1864 in *Nepřízeň v lásce*, no. 227. The postcard gives *já tě mám rád*, using intimate *tě* where Erben printed formal *vás*. [Erben, p. 146](https://eknihovna.nulk.cz/kniha.php?k=62&s=str0146&typ=ocr).

## Transcription doubts

- B1, *churavá*. The small mark over r is crowded by a descender on the line above. Four other words support its CH value. Treating this occurrence as doubtful leaves 77 secure groups and one probable group.
- B1, *obdržela*, and B2, *nacházejí*. The open-descender 9 gives Z. The looped g gives K. Independent transcription first confused them in these words.
- B2, *takové* and *hudebníků*. Reinspection supports 6 after d in the former and m after p in the latter.
- B2W09. Both readers saw n at the start of n6c4_n. Antal’s n → m gives *masim*. The Czech sentence requires *naším*, marked in brackets in both languages. The cause of the discrepancy is unknown.
- Underlined 4 is transcribed 4_ and decoded to base i. It occurs both where Czech requires í and in *vášnivě*, which has short i. Length, accents and most editorial punctuation in the Czech text are supplied.

The comparison counts written groups. It joins two hyphenated line breaks and keeps the written joins *namne* and *vtéto*, as well as *kéžby*. Applying the key to an independent transcription gave 73 of 79 at the final word boundaries. Checking the disputed signs on the image raised agreement to 78 of 79. Run `python3 verify.py` to reproduce the latter figure and the literal lines. [Key in this transcription](key.tsv).
