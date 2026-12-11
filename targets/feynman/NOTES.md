# Feynman ciphers nos. 2 and 3

David Vierra solved both messages in May 2023. Each line of the poem and each sentence of the prose starts on alphabet 1. The alphabets alternate by word. Even-length words are reversed after substitution and the spaces are removed. Vierra identified one exception, BREWS following ENGLAND on alphabet 2. [Vierra’s solution and alphabets](https://codewarrior0.github.io/cipher-blog/2023/05/27/feynman-solved.html)

## Ciphertext witnesses

Chris Cole posted both strings to sci.crypt on 20 December 1987. His printed contribution in January 1988 gives the same disputed characters. The 1987 strings also agree in full with Vierra’s transcriptions. Cole is the transmitter of the challenges. The surviving copies checked here do not establish who introduced the three source discrepancies listed below. [Cole’s post](https://groups.google.com/g/sci.crypt/c/u1O1W1mL7Fw) · [Cole, *Noesis* 22, p. 12](https://megasociety.org/noesis/22_titan_and_mega.pdf#page=12)

## Re-encryption

Run `python3 verify.py` in this directory. Positions below count ciphertext letters from 1 without spaces.

| Cipher | Matches | Positions where the intended reading differs from the witnesses |
|---|---|---|
| 2 | 259/261 | 114, expected M for the word A, witness N. 120, expected I at the end of encoded OF, witness R. |
| 3 | 230/231 | 110, expected M within INTERPRETATIONS, witness N. |

No. 2 uses lines 15–24 of A. E. Housman’s poem LXII. The program enciphers THERE IS, HOP YARDS and ALE IS as separate words. The last of these is inferred from the ciphertext where the printed poem has *ale’s*. ON TRENT matches at positions 101–107. [Housman’s numbered text](https://rpo.library.utoronto.ca/content/shropshire-lad-lxii-terence-stupid-stuff)

No. 3 begins with Feynman’s 1953 article. Positions 201–202 in the former DB copy were SZ. Cole’s post, the printed page and Vierra all have ZX. This gives the full word STUDIED. Both PHENOMENOLOGICAL and PRINCIPLES re-encrypt exactly. The remaining discrepancy is inside INTERPRETATIONS. [Feynman, *Physical Review* 91, 1291](https://doi.org/10.1103/PhysRev.91.1291)

## Dictionary decryption and reading

`decrypt.py` segments the ciphertext with the published alphabets and the Gutenberg corpus in `targets/beale/lmcorpus`. This optional dictionary check uses the Project Gutenberg cached text files (pg<ID>.txt) for IDs 1, 2, 3, 4, 5, 6, 7, 8, 76, 84, 98, 145, 158, 161, 174, 766, 1023, 1342, 1400, 1404, 2591, 2701, 4300, 25344. These books are external data. The letter-by-letter verification in verify.py uses only the target files. The verbatim machine outputs and the edited readings are kept separately in `texts/`. A segmentation error can occur even where the source letters re-encrypt exactly. The previous DB checks of September and October 2026 are recorded in the profile history.

The edited readings mark two supplied words among 67 enciphered words in no. 2 and one supplied word among 42 in no. 3. Printed poem word division is normalized to the enciphered units for these counts.
