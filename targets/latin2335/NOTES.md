# latin2335: BnF Latin 2335, f. 106r, a line after Ovid in the vowel cipher

Status: finished (already deciphered in print by É. Pellegrin, 1961; read here independently, her article found afterwards; write-up `docs/latin2335.html`)

Paris, BnF, Latin 2335 (Gallica `btv1b90778717`, black-and-white scan of a microfilm), 179 ff., a volume of four parts (Pellegrin). The third part, ff. 106-138, is of the 11th century (BnF
notice, Pellegrin). F. 106r (view 112, right-hand page) opens it with short notes: measures and the 22 works of the Creation, words from Solinus, the names of the Furies, Fates, Gorgons and
Harpies, and a definition of mechanics. The rest of the page is mostly blank, with one faint line at the foot. The left column of notes runs past the middle of the page. The notice says "avec note en
cryptographie (XIe s.)" and gives no reading. Then come an extract of Cassiodorus on rhetoric (ff. 106v-107, identified by Pellegrin) and Cicero's *De inventione*.
Found through the BnF catalogue in `research/sweep_2026-12-25_bnf_latin_pilot/` (lead 12316).

## Earlier work: Pellegrin 1961

Élisabeth Pellegrin, "Essai d'identification de fragments dispersés dans des manuscrits des bibliothèques de Berne et de Paris", *Bulletin d'information de l'Institut de recherche et d'histoire
des textes* 9 (1960), 1961, pp. 7-37, at pp. 31-32 (https://www.persee.fr/doc/rht_0073-8204_1961_num_9_1960_974, page images seen 25 Dec 2026): the note "signifie" *Littera celatos hec muta fatetur
amores*, each vowel being replaced by the next consonant of the alphabet, a system very common in the Middle Ages. Same reading, same key. Her entry does not mention Ovid, print the
cipher letters or say that the initial L is not on the page.

**How it was missed, then found.** The BnF notice links eleven scanned bibliography cards ("Consulter la fiche bibliographique numérisée"; Gallica `bpt6k140020t`, images 828-838). They were not opened before the
reading; the claims review of the page asked for them. The card for ff. 106-138 cites Pellegrin. Web searches on the shelfmark and on the words had not found her article. Lesson: open the scanned cards of a BnF
notice before saying that no reading is known.

A second card names her *Bulletin* 10 (1961), pp. 9-10, but those pages
describe nouv. acq. lat. 2335, another manuscript (https://www.persee.fr/doc/rht_0073-8204_1962_num_10_1961_986). Wilmart's notes (M. Th. Vernet, *Bulletin* 6, 1957, p. 17, https://www.persee.fr/doc/rht_0073-8204_1958_num_6_1957_948) were
opened by the claims reviewer and do not mention the line. The remaining cards cite further studies, editions and lists; those were not opened, nor the three titles of 2003, 2012 and 2018 in the notice. Not in Bischoff's survey (MIÖG 62, 1954, read
through), the project's DECODE harvest, Tomokiyo's index or GL.htm.

## Result

    kttfrb cflbtps hfc mxtb fbtftxr bmprfs
    [L]ittera celatos hec muta fatetur amores
    This silent letter confesses hidden loves.

33 letters, all with a value; only the initial L is supplied. The cipher is the common one: each vowel is written as the next letter of the alphabet (a = b, e = f, i = k, o = p, u = x), the
other letters stand for themselves. 15 of the 33 letters stand for vowels. The cipher does not mark whether b, f, k, p or x is a vowel or itself; here only one is itself, the first f of
fbtftxr (fatetur; the key alone gives "eatetur", which is no word).

The line is a hexameter, made after Ovid, *Metamorphoses* 9.516, where Byblis, in love with her brother, decides to write to him if shame stops her from speaking:

> littera celatos arcana fatebitur ignes ("a secret letter will confess the hidden fires")

The first two words are the same and stand in the same place; "arcana" (secret) has become "hec muta" (this, silent), the future "fatebitur" the present "fatetur", and "ignes" (fires)
"amores" (loves). That the line was made from Ovid's is our conclusion from this likeness; whether the scribe composed it or copied it is not known. *Littera* can be a letter of the alphabet or a letter one
sends; a coded line that calls itself a silent *littera* plays, we think, on both.

## How it was read here

The line has no vowels and many b, f, k, p and x, the mark of this cipher (Bischoff 1954, no. 11a, p. 4: replacement of the vowels "by the following consonant", ascribed to Boniface in a
Carolingian treatise, "extremely frequent"). The rule was applied unchanged; it gives six Latin words in metre. Ovid's line was recognised after the reading. Pellegrin's article was found last and gives the same six words.

The six agents who met the page in the sweep, as an unannounced control among other pages, recognised the cipher and are not counted as a second transcription, because they deciphered as they read.
**A blind second transcription** (`blind_transcription.txt`), by a separate AI agent of the same model family told to report shapes only and that the words are not normal Latin, gives the same 33 letters, four of
them marked doubtful.

No statistical test: 33 letters are below its floor of 40, and the key is a fixed rule, not a fitted one.

## The initial

No letter is visible before the k. The tall stroke at the left edge is the upright of the k. The L may have been left out for a coloured initial, or lost at the edge; the image does not show which. In the sweep
note of 25 Dec 2026 the stroke was first taken for the top of an l; corrected here. Pellegrin prints "Littera" without comment.

## Remaining gaps

- none in the cipher.

## Transcription doubts

- f (word 1, fourth) - read: f; checked: image, decode, transcription; only traces of the cross-bar; e is wanted.
- c (word 3) - read: c; checked: image, decode, transcription; the bar of the f runs into it; hec.
- b (word 5, second) - read: b; checked: image, decode, transcription; bowl faint; fa-.
- m (word 6, second) - read: m; checked: image, decode, transcription; third stroke very faint; amores.
- hook below the line between h and f (word 3) - read: the tail of an ę; checked: image, decode, transcription; probable; the notes above write filię, Gorgonę and Arpię with it, and haec is often hęc.
- stroke after the last r of word 5 - read: a flourish; checked: image, decode, transcription; no abbreviation is needed.

## Escalation

- [x] siblings: views 111-113 (ff. 104v-107r) seen; no other cipher there. The rest of the volume was not paged; the notice names no other.
- [n/a] clear-pages: no copy in clear.
- [x] known-keys: the common vowel cipher fits.
- [x] print: deciphered by Pellegrin 1961, pp. 31-32.
- [n/a] key-rebuild: key complete.
- [x] retry: words 1, 5 and 6 read again on native-size crops.
