# Piero de’ Medici on Virginio’s contract, lead 2312

The writer, whom the archive’s inventory identifies as Piero di Lorenzo de’ Medici, reports that Virginio had agreed terms for five years at thirty thousand ducats a year, with additional revenue from salt and hearths. He reckons the additional amount at six thousand and calls the arrangement a great expense. The manuscript spells the first name four times. The identification with the condottiere Gentil Virginio Orsini is an inference. The writer also discusses Virginio’s ability to find another employer in Italy and what the king has to fear from the pope. Several signs remain unresolved near the end.

## Manuscript and key

**Archivio di Stato di Firenze, Mediceo avanti il Principato XVIII, doc. 211**, marked 242 in the upper right, recto image 20865. The archive’s inventory attributes the undated letter to Piero di Lorenzo de’ Medici writing to an unnamed Florentine ambassador at the French court. The original’s eight lines of mixed writing begin in the lower half of the recto. XVII, doc. 211 is a different letter. The verso of the correct item has no contemporary decipherment visible. [Original recto](https://archiviodistatofirenze.cultura.gov.it/map/riproduzione/?id=20865) · [Verso](https://archiviodistatofirenze.cultura.gov.it/map/riproduzione/?id=20866) · [Francesco Morandini, inventory I, printed p. 326](https://archiviodistatofirenze.cultura.gov.it/asfi/fileadmin/risorse/allegati_inventari_on_line/s13_inventario.pdf#page=326)

**MAP LXXII, doc. 183** is docketed “Cifra con Paulantonio Soderini”. The published Milan embassy key was reconstructed for other letters by aaymeloglu, with additional doubled-consonant shapes checked against contemporary interlinear glosses. The handwriting of XVIII 211 differs. Its first four cipher signs nevertheless yield *come* directly. The word *Virginio* is written with different representatives of the same letters on successive occurrences. The amount and term are written alphabetically. We used the sheet and aaymeloglu’s earlier work for the individual readings. The original sheet gives *S. Virginio* as number 26, but the writer spells out his name in this letter. The sheet’s endorsement does not establish the identity of this letter’s recipient. [Original sheet](https://archiviodistatofirenze.cultura.gov.it/map/riproduzione/?id=79536) · [Endorsement](https://archiviodistatofirenze.cultura.gov.it/map/riproduzione/?id=79537) · [Previous key reconstruction and attribution](../../targets/milan1494/aaymeloglu/README_aaymeloglu.md)

## Reading of the cipher passages

Line numbers count from the first mixed line. Brackets in the Italian mark difficult signs or a gap. Accents, apostrophes, capitalization, punctuation, word division and the choice between u and v are editorial. Italic text within the readings is clear writing on the leaf. The precise date is open.

| Line | What the key and manuscript give |
|---|---|
| 1 | come *Luca a mover…* condotta di Virginio. The next clear words report that someone had communicated the following news. |
| 2 | Virginio essere acconcio per cinque anni con trenta mila ducati l’anno |
| 3 | *oltre* a sali et fuochi [d]e’ contadi, che credo siano semila. A me [p]are una |
| 4 | grande spesa, *maxime perché* Virginio non è apto a trovare l[…]ogo |
| 5 | in Italia con altri. The clear writing asks about mentioning the matter discreetly. |
| 6 | […]s[i] [l]ontano, come da voi, non credo […]i male. |
| 7 | *tanto più perché* [s]se ’l re del papa non ha da temere et Virginio non |
| 8 | ha altro luogho che […] suo |

*Acconcio* here means engaged on terms. *Sali et fuochi* refers to salt and hearths as sources of revenue. The manuscript does not repeat a currency after *semila*. The code stream after *trovare* is provisionally *l[t]ogo*. Another *luogho* is securely readable in the final line. The sequence after the last *che* remains open, as do the precise forms in line 6 and the initial doubled s in line 7.

## Replay

Run `python3 replay.py` inside this directory. It applies the existing [key table](../../targets/milan1494/aaymeloglu/key.json) to the [line-by-line transcription](transcription.tsv). If working outside the DB tree, pass the key file as the first argument. The output retains uncertainty marks and has no inserted spaces. A colon in a sign label selects one of the possible values already listed in the key. A tilde marks a doubtful shape identification. A question mark starts an unidentified sign. Dots in the output represent nulls. The looped line-end flourish, the crossed bars, and the other proposed nulls can be compared with the original sheet’s *Nulle* row. The T-shaped h in the last line is in its h column. Null groups are counted as transcribed shapes, so merged flourishes can change the total.

Readers. All readers named here are AI agents working for Andrew Beling (Claude Opus models); no person has checked the signs. The transcription and reading were made on 6 December 2026. A second agent checked the original and the archival key on 6 December 2026 before seeing this transcription. It independently recovered Virginio, five, thirty thousand ducats, *el re del papa non ha da temer[e]* and *Virginio non ha altro luogho … suo*. It could not establish the doubled letters in *anni* and initially read *non altri* in line 5. On reinspection the first bar there has one dot below and the final bar has dots above and below, the c and n classes respectively. The intervening π is o. The preceding word *Italia* ends in parallel strokes, which stand for a. These details give *in Italia con altri*. The earlier readings of *ss* and *tt* from glosses, and the fitted *nn* and *cc* carry the qualifications in the earlier key reconstruction.

A third agent, on 9 December 2026, read lines 2 and 7 sign by sign from the original and the key sheet without seeing any earlier reading. It agreed on all 56 signs of line 2 and on 37 of the 38 signs of line 7. The one difference is the second sign of line 7: this transcription reads a doubtful *ss*, the third reader a null, giving *el re* instead of *[s]se ’l re*. Lines 1 and 3–6 and 8 rest on the first transcription and the second reader’s partial check.

The early shape transcript was recorded before consulting this key. A statistical substitution search on it suggested the twice-repeated name, alongside mostly unreadable output. The Florence key then supplied independently checkable words throughout the letter, including the monetary terms. The sign labels provided here reflect a second visual pass with the key available. The present contribution covers the ciphertext reading. Historical dating by comparison with a separately dated contract remains open. No earlier printed reading of this leaf was found: a full-text search of Desjardins, *Négociations diplomatiques de la France avec la Toscane*, I (1859), which prints Florentine correspondence with France of these years, found none of the passage’s distinctive words (*fuochi*, *cinque anni*, *semila*, *non ha da temere*).

Andrew Beling (ajbeling), with AI agents, 6 December 2026.
