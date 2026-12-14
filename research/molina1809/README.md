# The Molina musical cipher, 1809

A clerk could read this score without playing it. The notes give letters by their height on the staff. The table has three clefs. The C clef reads the seven visible staves, starting with *El Gobierno ha aprobado lo que he propuesto* (“The government has approved what I proposed”). The writer goes on to promise compensation and asks the recipient to report how reliable each piece of news is.

The contribution here is a [bar-by-bar replay](comparison.tsv) against the manuscript clear copy. It covers 318 noteheads in 73 uncancelled bars. The clear copy was available throughout. No independent decipherment or whole-message percentage is claimed.

## Sources and earlier readers

- Archivo Histórico Nacional, Madrid, ESTADO 80, N, Junta de Molina de Aragón. The item suffix remains unconfirmed. The mark on the manuscripts may read 194. The date 8 May 1809 belongs to the forwarding letter. The musical message itself has no confirmed date.
- Ana Carpintero Fernández reproduces the score and key in [figure 7, printed p. 109](https://anuariomusical.revistas.csic.es/index.php/anuariomusical/article/download/113/114#page=31) and the [handwritten text on p. 110](https://anuariomusical.revistas.csic.es/index.php/anuariomusical/article/download/113/114#page=32). The continuous prose and correspondence of the bar lengths support reading the latter as a clear copy. Its writer is unidentified.
- Andrés Cassinello Pérez published the text in [Ejército 654 (1994), PDF p. 81](https://publicaciones.defensa.gob.es/media/downloadable/files/links/r/e/revista_ejercito_654.pdf#page=81). He describes two surviving reports and records a royal order crediting José Cannoch with deciphering a seized sheet of music. Which report the order refers to remains uncertain. Carpintero spells the name Cannock.

## Checking the notes

Number the bottom line 0, then count up by one for each space or line. Negative values fall below the staff. The C-clef column gives the [positions used in the first four staves](key-c.tsv). A small mark distinguishes LL (8+) from L (8), and RR (15+) from R (15). The latter is used in the lower staves and supplied in the script. One head can therefore stand for two letters. Count ledger lines rather than absolute height when a staff curves.

Run `python3 -I replay.py` in this folder. It reads [staves 1–4](staves.tsv) and [5–7](later-staves.tsv), applies the two documented [editorial decisions](later-overrides.tsv), then compares the result to the [first](clear-bars.txt) and [second](later-clear-bars.txt) parts of the clear copy. The clear text has been aligned to bars, capitalized, stripped of punctuation and written with V for U. Staves 2 and 3 split the word CVE / NTE. The position ledger preserves the initial doubtful B in the last bar of staff 7. Its placement below the line resembles the B in 7.10, so DEBE is probable.

The two texts differ in four bars. The score gives I where the clear text has Y at 2.9 and 5.10, and IA for YA at 6.9. At 3.4 it gives RECONPENSA for RECOMPENSA. The fifth head lies on the second ledger line above the staff, the position of N. The cancellation at 4.12 remains unread. The score reproduction ends at DEBE while the manuscript text continues.

Andrew Beling directed this work with GPT-6.2 Sol readers. A second reader checked a sample of the first four staves, resolving four initial pitch differences on enlargements. Both readers transcribed the lower staves separately. On comparison the small marks at 5.9 and 6.10 support the doubled R in OCVRRAN and RRECIBIRA. The enlarged images and the clear text informed the final choices.
