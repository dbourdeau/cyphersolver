# Paris, BnF, Éthiopien d'Abbadie 96, f. 2r: the "speech of the scholars", a secret writing with its key

Status: read in part (28 Dec 2026). The key stands on the page; five words read, four of them checked by the clear word beside them. Two short words and the faded right edge are open. Not checked by a person who reads Ge'ez.

Colour photographs: Gallica btv1b525002774, view 5 (f. 2r), fetched through openapi.bnf.fr: <https://gallica.bnf.fr/ark:/12148/btv1b525002774/f5.item>.
The book: *Hatata qeddest*, questions and answers of Athanasius and Antiochus and others, parchment, 15 x 11 cm, 151 leaves, 16th century (Chaîne). The notes are by later hands and undated; they were there by 1859 (d'Abbadie).

## Earlier notices

- A. d'Abbadie, *Catalogue raisonné de manuscrits éthiopiens* (1859), no. 96, p. 106: three badly written pages and "écriture secrète, dite des Liqawnt".
- M. Chaîne, *Catalogue des manuscrits éthiopiens de la collection Antoine d'Abbadie* (1912), no. 96: scribe's notes in a so-called secret writing (given as f. 1v; the notes are on f. 2r, facing it).
- Neither explains or reads it. The Archives d'Abbadia notice (inventaire 70) does not mention it.

## What is on the leaf

- f. 1v and f. 2v: ordinary Ge'ez.
- f. 2r, upper half: a prayer to bind evil spirits ("as you bound Beryal ... with chains of fire"), ordinary letters without word dividers; only parts read. Not cipher.
- f. 2r, four thin lines: the key. Title በላዕለ፡ ነገረ፡ ሊቃውት, "above/on: speech of the scholars", then "በለ ቤት፡ መ" = "in the house of l: m", and so on.
- f. 2r, four thicker lines: words in cipher, most with the clear word.
- ff. 83 and 84, slips bound in: an Amharic recipe for headache and a list of ordinary words, in clear (our reading of a few words; Chaîne sees a magic formula on them).

## The key (`key.tsv`)

h-ʾ, l-m, s-ṣ, r-n, q-g, t-d, [k-w], y-z, ṭ-p̣, f-b, then letters of Amharic (ž?-p?, ǧ-?, š?-č̣). Consonants change places in pairs; the vowel (order) of each letter stays. Letters of equal sound (ḥ, ḫ = h; ʿ = ʾ; ś = s; ḍ = ṣ) count as one.
The list follows the alphabet; b is passed over and comes last as the partner of f.
A "house" (ቤት) is a letter with its vowel forms, a usual Amharic way of speaking (general knowledge, not from a source). The leaf writes ሊቃውት, without the n of ሊቃውንት.
**Weak points:** in the pair k-w the k is under a blot and traces after "house" fit w; it rests mainly on ክርስቶስ; of the pair y-z only the z is clear, its place in the alphabet gives y. The partners of the Amharic letters are uncertain or not read; no word uses them.

## The words

    ጸርጸመድ  ->  ሰንሰለት  chain    clear word in the line below
    ትርቅም   ->  ድንግል   virgin   clear word next to it
    እፍጽድ   ->  ኅብስት   bread    clear word next to it (h for ḫ)
    ለፍምህ   ->  መብልዕ   food     clear word next to it (ʾ for ʿ)
    ውንጽ ዶጽ ->  ክርስቶስ  Christ   needs k-w; in the line below stands ክ, perhaps a short form; ዶጽ weak by shape (the last sign may be ፅ, same sound)
    ህቅዪ?ፍ  ->  እግዚ.ብ  perhaps እግዚአብሔር, God, shortened; in the line below stands እግ, perhaps a short form: not counted as read
    ተከ     ->  ደወ (with k-w); the word below is ደዎ, ደዋ or ደዌ: the same consonants. ደዌ would be "sickness" (about even odds): not counted as read

Signs in `cipher_words.txt`: 28; read 22 (17 checked by the clear word, 5 for Christ).
Line 2 seems to answer line 1 word by word (noticed by the claims review of 28 Dec 2026). After እግ perhaps እግር፡ ብ[ረ]ት, "foot iron", fetters (about even odds); its cipher would have stood in the lost right end of line 1.
The short forms ክ and እግ are explained from general knowledge, not from a source.

## Checks

- `decode.py` applies the swap by the order of each sign: 4 of 4 clear words match.
- A separate reader (Claude, given only the pictures) transcribed all eight lines first and then found the same substitution, the same four pairs, and ክርስቶስ. It read the first sign of ሰንሰለት as ከ or ሰ, and the ግ of ድንግል as ማ by shape.
- Prior art: catalogues of d'Abbadie, Chaîne (two collections), Zotenberg, Wright, the ten EMML volumes, Macomber's Jerusalem and Cairo inventories searched as text; three web searches. Nothing on this rule. Not seen: C. Conti Rossini's entry on this book (*Journal asiatique* 1912-1915; the parts of 1912 and 1915 were searched, the part of 1913 was not available), W. Leslau's articles on Ethiopian argots, *Encyclopaedia Aethiopica*, Bosc-Tiessé and Wion 2010.
- Wright's catalogue mentions a list of "alphabets or modes of writing" on f. 48b of a British Museum book (printed p. 17); not seen, may be related.

## Remaining gaps

- ተከ and the first word of line 2 - read: not read; checked: image, two readers; blocked: an erasure and no clear partner
- ህቅዪ?ፍ - read: perhaps God, shortened; checked: image; blocked: illegible, a letter seems missing
- right ends of the lines - read: traces; checked: colour photograph, enhanced; blocked: illegible, faded and stained
- pairs of the Amharic letters - read: ž-p, š-č̣ uncertain; checked: image; blocked: too short, no word uses them

## Escalation

- siblings: ff. 1-2, 83-84 and 85 of the book looked at; no more cipher
- clear pages: four clear words used
- known keys: the key is on the page
- print: see Prior art
- key rebuild: not needed
- retry: better light (ultraviolet) on the leaf could give the right edge; needs the library
