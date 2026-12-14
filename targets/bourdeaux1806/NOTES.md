# Bourdeaux’s Berlin dispatches 57 and 94

The Dutch Foreign Ministry filed a French clear copy inside each of these cipher dispatches. In both cases the copy has the same serial, place and date as the surrounding cipher. After the inserted copy the original cipher resumes and ends beside Bourdeaux’s signature. Brice Dudout identified the two cipher examples in his survey of inventory 260. These readings concern only dispatches 57 and 94 in lead 7049. [Finder’s report](https://github.com/dbourdeau/cyphersolver/issues/1519) · [Nationaal Archief inventory](https://www.nationaalarchief.nl/onderzoeken/archief/2.01.08/invnr/260)

| Dispatch | Cipher begins | French copy | Independent identification |
| --- | --- | --- | --- |
| 57, 19 July 1806 | 0037R | 0038R–0039R | The receipt of 25 July records Haugwitz’s confidential communication on recognition of the king of Holland. |
| 94, 7 November 1807 | 0540R | 0541R–0542L | The copy repeats the date and serial. The cipher closing follows on 0543R. |

The ministry sent a copy of the July dispatch to the king. Its later entry records instructions to pass the contents to Brantsen. In the November dispatch Bourdeaux distinguishes proposals from agreed terms. His figures leave 64 million to pay and envisage four years at 15 million annually. The French copy gives both figures. [Ministry receipt](https://www.nationaalarchief.nl/onderzoeken/archief/2.01.08/invnr/46/file/NL-HaNA_2.01.08_46_0039) · [Forwarding entry](https://www.nationaalarchief.nl/onderzoeken/archief/2.01.08/invnr/46/file/NL-HaNA_2.01.08_46_0049)

The editions transcribe and translate the enciphered bodies from the period copies. Accents, capitals and punctuation in the French are lightly normalized. The separate literal output records the result for each group under Dudout’s published partial French key for St Petersburg. It gives *actuel des choses* on 0037R and *l’Empereur* under 99+ in November. Blank squares mark groups without a usable value. On the published word-order measure the scores fall below the 0.85 threshold for both dispatches. [Key and protocol](https://github.com/dbourdeau/cyphersolver/tree/main/targets/bourdeaux1808)

## Transcription doubts

- Doubtful groups, read: 722"? (0040R line 11), 802? (0041L line 14), 259? (0042L line 10), 454"? (0540R line 16) and 167"? (0541L line 11). Checked: image, decode. These groups retain their marks and have no value in the literal output. A bare hyphen is a divider. The superscripts are transcribed as two dots (:), two slanting strokes ("), a rising check (v), a wavy stroke (~), a cross (+), or two horizontal strokes (=).

Run `python3 verify.py` to replay every group and repeat Dudout’s published comparison with the French bodies.
