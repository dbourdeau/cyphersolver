# Colophon cipher of Frater C. de Niwnburch: Mainz, Wissenschaftliche Stadtbibliothek, Hs I 280, f. 51vb (23 April 1330)

Status: already solved (prior decipherment printed in Gerhard List's 2006 catalogue; 14 of 14 words exact key match, 100.0%; 13 of 14 = 92.9% if the scribal omission *Pereginus* for *Peregrinus* is counted as a hole; fixed medieval vowel-shift rule). This package adds the image-verified diplomatic transcription, corrects a catalogue misprint (`Lkbkcps`, not `Ikbkcps`), explains the three trailing `phps` groups, and provides a formal key, deterministic decoder, statistical control, and English translation.

Mainz, Wissenschaftliche Stadtbibliothek, Hs I 280, f. 51vb (parchment, 51 ff., 16.5 x 12.5 cm). Open IIIF3 facsimile via Universitätsbibliothek Heidelberg (*Bibliotheca Cartusiana Moguntina – digital*, `mzstb_hs_i_280_051v.jpg`).

## How the cipher works

The three enciphered lines use the standard medieval next-consonant vowel substitution (*notae sancti Bonifatii*, Bischoff 1954, Type 11a): each Latin vowel is replaced by the next consonant in the medieval alphabet (`a -> b`, `e -> f`, `i -> k`, `o -> p`, `u -> x`), while consonants remain unchanged. Because the mapping is non-injective, five cipher letters (`b`, `f`, `k`, `p`, `x`) are ambiguous between an enciphered vowel and their own literal consonant value:

- `b` = `a` or literal `b` (as in `Lkbkcps` = *Libicos*)
- `f` = `e` or literal `f` (as in `frfqxfns` = *frequens*)
- `k` = `i` or literal `k` (as in `kbrtbgp` = *Kartago*)
- `p` = `o` or literal `p` (as in `pfrfgknxs`, `dftfmpprf`, `trkxmphps`, `phps`)
- `x` = `u` or literal `x` (as in `Explkckt`, `dxxkt`)

Worked line (line 2, letter by letter):

```
Cipher:  G b z b   f r f q x f n s   L k b k c p s   d x x k t   k b r t b g p
Rule:    G a z a   f r e q u e n s   L i b i c o s   d u x i t   K a r t a g o
```

Note the two non-injective collisions in this single line: `dxxkt` represents *duxit* (first `x` = enciphered `u`, second `x` = literal `x`), and `kbrtbgp` represents *Kartago* (initial `k` = literal `k`, whereas elsewhere `k` = enciphered `i`). At the start of line 1, the capital `E` of `Explkckt` (*Explicit*) is left unenciphered, whereas `Ft` (*Et*) shifts capital `E` to `F`.

## What was happening

Mainz Hs I 280 is a parchment sermon manuscript containing the *Sermones de tempore* of the Dominican preacher Peregrinus of Opole (c. 1260–c. 1333). The plaintext colophon directly above the cipher on f. 51vb dates its completion to St. George's Day, 23 April 1330, and names the scribe and first owner, Carmelite friar C. de Niwnburch:

> *Explicit peregrinus de tēpe per circulū anni. Hoc opus conpleuit fr̃. C. de Niwnburch ordinis bt̃e marie de monte carmeli. Anno dñi. m°. ccc°. xxx°. in die Georii mr̃is. Esse mei memores rogo uos mea sc̃pta legentes.*

Immediately below that scribal verse, the same hand adds three lines in vowel-shift cipher repeating the explicit (*Explicit Pereginus de tempore*) followed by a well-known medieval Latin hexameter (*Et Gaza frequens Libicos duxit Kartago triumphos*, Walther, *Initia carminum* I 7128 / *Proverbia* II 10259), which contains all five Latin vowels and served as a scribal school verse. The three trailing groups `phps phps. phps.` repeat the last four cipher letters of `trkxmphps` (*triumphos*, where `phps` encodes the final syllable `-phos`), filling out the end of the line as a playful refrain. Beneath the cipher, the scribe repeats his Carmelite ownership note in clear (*Iste lib' est fr̃is C. de Niwnburch ordinis bt̃e marie de monte carmeli*); later 14th-century hands record the priest Conradus dictus Cothe de Hoylend and the Mainz Charterhouse (*Cartusienses Maguntie*).

## Files

- `transcription.txt`: diplomatic transcription of the three enciphered lines on f. 51vb (80 cipher letters, 13 manuscript groups = 14 reading words).
- `key.tsv`: the five-vowel next-consonant substitution table.
- `decode.py`: standard-library decoder (`--check` regenerates `decryption.txt` and verifies `reading.md`).
- `decryption.txt`: unedited mechanical output of `key.tsv` on `transcription.txt`.
- `reading.md`: Latin reading in the scribe's own orthography.
- `translation.md`: English translation.
- `replay.py`: adapter for `docs/_replay.py`.
- `control.py`: exhaustive 120-permutation and 1,000-random-key statistical control.
- `profile.json`: machine-readable target profile.

## Transcription doubts

- `pfrfgknxs` (line 1, word 2) - read: `Pereginus` (for *Peregrinus*); checked: enlarged image `mzstb_hs_i_280_051v.jpg`, decode. The parchment unmistakably omits the second `r` (`p-f-r-f-g-k-n-x-s`, 9 letters); the scribe's spelling is preserved in `reading.md` and modernized in `translation.md`.
- `Lkbkcps` (line 2, word 3) - read: `Libicos`; checked: enlarged image `mzstb_hs_i_280_051v.jpg`, decode. Gerhard List's 2006 catalogue prints `Ikbkcps`, but the parchment shows a Gothic capital `L` (distinct from the initial `I` of `Iste` two lines below).
- `kbrtb / gp` (lines 2–3) - read: `Kartago`; checked: enlarged image `mzstb_hs_i_280_051v.jpg`, decode. The word breaks across the end of line 2 (`kbrtb`) and start of line 3 (`gp`) without a hyphen; joined as `kbrtbgp` in `transcription.txt`.
- `phps phps. phps.` (line 3) - read: `phos phos phos`; checked: enlarged image `mzstb_hs_i_280_051v.jpg`, decode. Repeats the final four cipher letters of `trkxmphps` (*triumphos*) three times as a line-filling echo.

## Remaining gaps

None. All 14 words (80 cipher letters) are legible on the open scan and match the medieval next-consonant vowel rule without gaps.

## Escalation

Not needed: complete reading.

## Prior art

Gerhard List, *Die Handschriften der Stadtbibliothek Mainz*, Bd. III: *Hs I 251–Hs I 350* (Wiesbaden: Harrassowitz, 2006), entry for Hs I 280, identifies the system via Bernhard Bischoff (*Übersicht über die nichtdiplomatischen Geheimschriften des Mittelalters*, 1954, p. 4) and prints the Latin decipherment (*Explicit Peregrinus (Pereginus) de tempore. Et Gaza frequens Libicos duxit Karthago (Kartago) triumphos*), leaving the trailing `phps phps phps` unglossed and printing `Ikbkcps` for manuscript `Lkbkcps`.

## Images checked

Full-resolution open IIIF3 image `mzstb_hs_i_280_051v.jpg` (Universitätsbibliothek Heidelberg / Wissenschaftliche Stadtbibliothek Mainz) inspected directly via enlarged grayscale crops of column b.

## Provenance and licence

Transcription, key table, scripts, statistical control, reading, notes, and translation by Andrew Beling (`ajbeling`), with AI agents, released under CC BY 4.0. Source facsimile viewed via the open IIIF3 viewer of Universitätsbibliothek Heidelberg / Wissenschaftliche Stadtbibliothek Mainz (no images committed).
