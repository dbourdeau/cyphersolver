# Charles de Danzay to the Cardinal of Lorraine, Copenhagen, 27 January 1557

Danzay, the French envoy in Denmark, reports the king's preparations at sea and his weak state of health. He fears the Queen will prevent a loan to the king and explains the influence of the chancellors. He proposes arranging money at Augsburg through merchants of Lyon so it can be recovered in Denmark for an embarkation.

**Read: 125 of 129 cipher words (96.9%).** This is a fuller reading of a letter already partly deciphered, not a first decipherment. The [French reading](reading_fr.md) and [English translation](translation_en.md) include the clear prose and mark the four remaining cipher-word holes. The [transcription](transcription.txt) and [literal decryption](decryption.txt) carry corresponding labels for each cipher line; the [key](key.json) shows the assigned values and [word ledger](words.tsv) the count.

**Zenodo DOI:** [10.5281/zenodo.24965251](https://doi.org/10.5281/zenodo.24965251) (all versions; v1.0.0 is [10.5281/zenodo.24965252](https://doi.org/10.5281/zenodo.24965252)).

## Manuscript and earlier work

Bibliothèque nationale de France, Manuscrits, français 20140, ff. 35r–36r, address f. 36v. The written date is 27 January 1557. [Gallica, views 69–72](https://gallica.bnf.fr/ark:/12148/btv1b52521512h/f69.item); [Cyphersolver catalogue 2746](https://cyphersolver.com/solve/2746.html).

Satoshi Tomokiyo reconstructed the 1557 cipher from three deciphered sister letters and published the table in [Danzay's Ciphers](https://cryptiana.web.fc2.com/code/danzay.htm). Ryan Turner applied it to this letter, publishing a transcription and substantial partial mechanical decipherment of f. 35 and f. 36r, with gaps. See [Turner's audit and files](https://github.com/NoAutopilot/cipher-lab/tree/91967a33697d756d767c0e2779cb867f8ace050a/ciphers/fr20140-danzay-1557). Cyphersolver's [catalogue correction](https://github.com/dbourdeau/cyphersolver/pull/1178) records that history. Both researchers receive credit; this edition checks the signs against the manuscripts and extends the reading and translation.

## Recovery and evidence

The first reconstruction reused Tomokiyo's 1557 table. Signs not covered by it were tested against contemporary marginal decipherments in the same volume, especially ff. 24v–27v and 30v–34r. The capital D supplies *est*, the dotted oval supplies *argent*, and three uprights crossed by one bar supply *Roy*. The money sign occurs in the financial passage on f. 33r and next to *pardeca* on f. 26r. This recovers *qu'il ne preste argent au Roy* and *quelque argent [à] Augsbourg*. The royal-title passage on f. 32v supports *est*. The repeated hooked mark is treated as a probable filler rather than an independently certain value. [Key evidence](KEY_EVIDENCE.tsv) gives the witnesses, and [transcription doubts](TRANSCRIPTION_DOUBTS.md) lists the unresolved readings.

Four holes remain: *[?Il]* (the sign gives *le*), *[à]* before Augsburg (supplied, not encoded), the supplied vowel in *aiseem[e]nt*, and the unexplained initial *[e]* before *ung ambarquement* (extent unknown; one minimal word counted). Clear French words and the five clear-hand instances of *Et* are excluded from the cipher-word count, as are fillers. No historical key sheet is asserted.

The full clear prose is a provisional collation from the page images; doubtful clear readings are marked separately and do not affect the cipher count. The edition is a candidate submitted for independent review, not a claim of external acceptance or priority over all printed editions. [Sources and rights](SOURCES_AND_RIGHTS.md).

## Reproduce the edition

Run `python3 code/reproduce.py`. It reapplies the key line by line and checks the literal stream, word ledger, edited reading and count using the Python standard library. It does not establish the palaeographic value of a sign independently of the images.

## AI disclosure

Google Gemini transcribed the cipher in independent passes and extended the key against the marginal evidence. OpenAI Codex audited the readings, checked key assignments and prepared the edition with its clear-prose collation. Anthropic Claude coordinated the work and adjudicated intermediate readings. These checks were performed with AI tools; the edition has not been checked word by word by a human specialist. Craig Vander Galien directs the edition and takes responsibility for it.
