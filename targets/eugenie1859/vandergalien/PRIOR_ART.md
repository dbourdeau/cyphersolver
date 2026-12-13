# Prior art: Napoleon III's draft of 2 August 1870 and code E

The question: has anyone already said that the code groups in Napoleon III's draft of 2 August 1870 (Archives
nationales, 400AP/68) are code E, the Emperor-Empress book of 1859, or published values of that book taken from it?
"Not found" below means not found by these queries in these places. It does not mean that nobody has done it.

Two passes: the research lane's searches of 11 Dec 2026, evening Central time (Claude Fable 5.2; 78 queries with
counts), and a fresh pass when this folder was made, 12 Dec 2026, 04:35-04:55 UTC (Claude Opus 5.5).

## Earlier pairing of this draft and clear text

Jozef Krajčovič published the draft, its groups and their pairing with a clear copy in the same fonds
in [“Imperial code”, 27 November 2026](https://github.com/kjfriedo/fr-1870-ciphers/blob/a54d513a3f47c61c4e201ec12947c20e499d62ec/README.md#imperial-code-emperor--empress). He reads 781 for the sixth group.
The contribution here is the identification with code E and the syllable alignment using Bapst’s printed text.
Daniel Bourdeau pointed out this repository. On 12 December we checked its README directly for
“1255 658 30”, “Vimercati” and “AE/II/1958”. It pairs the clause with the groups without assigning
individual syllables or identifying the book as code E. His [note on the 7 August telegram](https://github.com/kjfriedo/fr-1870-ciphers/blob/a54d513a3f47c61c4e201ec12947c20e499d62ec/notes/sk/Tant_kod_napoleon_III_vs_AE-II-1958.md)
concerns a separate document. See the image test in [NOTES](../NOTES.md).

## The clear text: in print since 1906

The sentence the groups stand for is printed in clear, not as a decipherment, and without the code groups:

- Germain Bapst, *Le maréchal Canrobert : souvenirs d'un siècle*, IV (Paris, Plon, 1909), p. 199: "... Nous
  t'embrassons tendrement. Je saurai tenir à Vimercati le langage qu'il convient." Checked on the page image
  (https://archive.org/download/lemarchalcanrobe04baps/page/n212.jpg) by the review (OpenAI GPT-6.2 Sol).
- The same sentence, with "qui convient", in a 1906 volume on the Défense nationale (Genevois,
  https://books.google.com/books?id=6xSaXD7KWWcC) and in *La Revue hebdomadaire* 1908
  (https://books.google.com/books?id=XnRJAQAAMAAJ); later in the *Journal des sciences militaires* 1911 and
  *La direction de la guerre* 1912 (Google Books feed, 11 Dec 2026).
- *Les derniers télégrammes de l'Empire* (Paris, Beauvais, 1871; Internet Archive `lesdernierstlgr00unkngoog`) prints
  the telegram without its last sentence, and its editor says the telegrams of the Empress's register "étaient
  traduites en un chiffre spécial, indéchiffrable pour les employés du télégraphe".

None of these sets the sentence beside the number groups of the draft, or names the code.

## Searches for the identification and the values

| Where | Query or material | When | Result |
|---|---|---|---|
| Cyphersolver repository, upstream main `f1c8b7c27` (unchanged between the two passes) | "Vimercati", "400AP/68", "chiffre spécial", "baptême du feu", "Hubaine", "2 August 1870", "2 août 1870" | 11 Dec (lane: the whole tree, catalogue, leads, research notes); 12 Dec (catalogue.json, contributors.json, results.json, `targets/eugenie1859` read in full, and all built pages `docs/*.html`) | No matching draft identified in this tree. The target covered June 1859. |
| Cyphersolver issues and pull requests, open and closed (`gh search issues --include-prs`) | eugenie1859, eugenie1870, Vimercati, Hubaine, 400AP/68, "Napoleon 1870", "Eugénie 1870", "code E", "chiffre spécial", "Napoléon III 1870" | 12 Dec 04:38 UTC | The eugenie1859 issues and PRs (#39, #74, #194, #201, #285, #327, #328, #768, #1122, #1157 and others) are all about 1859. Nothing on 1870. The only "1870" hit is PR #1870, Leopold 1680 (a PR number). |
| Cyphersolver open pull requests | the files of all 39 open PRs | 12 Dec 04:39 UTC | none touches `targets/eugenie1859` or names Napoleon or Eugénie |
| GitHub code search | "tenir à Vimercati", "Vimercati chiffre", "Vimercati cipher", "1255 658 30", "1352 785 181", "eugenie1870", "400AP/68", "chiffre spécial" 1870, "Napoleon III Eugenie 1870 cipher", "Impératrice chiffre 1870", Vimercati | 12 Dec 04:40-04:47 UTC | The search missed the relevant README in kjfriedo/fr-1870-ciphers. The direct check above supersedes this search. |
| GitHub repository search | the same queries, "napoleon cipher", "eugenie cipher", "eugenie chiffre" | 12 Dec 04:40-04:41 UTC | This pass also missed kjfriedo/fr-1870-ciphers. “Napoleon Code E” returned Jcode1956/1859-Napoleon-Code-E (Jimmy Apples' 1859 work, already in `apples/`). |
| Zenodo (records API, through a fetch agent; direct calls from this network return 403) | Vimercati; "Eugénie 1870 chiffre"; "Napoleon III code E 1859" | 12 Dec | no relevant record (organology entries for other Vimercatis, artworks) |
| DataCite, Zenodo client | Vimercati AND (chiffre OR cipher); Eugenie AND 1870 AND (chiffre OR cipher OR telegram); Napoleon AND 1870 AND cipher; Hubaine; "Code E" AND Napoleon | 12 Dec 04:41 UTC | 0 each. Control: "Liliencron" gives 5. |
| Cryptiana, "Codes from the time of Napoleon III" (https://cryptiana.web.fc2.com/code/napoleoniii.htm, last modified 30 Aug 2020) | read | 12 Dec | About Daniel Tant's 2,300-group diplomatic code of about 1865-67 and an 1870 army code page (AN F/90/11676); nothing on the Emperor-Empress code, 2 August 1870 or Vimercati |
| Cryptiana, GL.htm (Lasry's solutions), section "NAF 11355 - Emperor-Empress code" | read | 12 Dec | June 1859 only; mentions Jimmy Apples' work; no 1870 |
| Daniel Tant, ARCSI, old codes (https://www.arcsi.fr/fichiers_Tant/Tant_CodesAnciens.php) | index; "Code napoléonien III" (377.pdf) and "Code de Napoléon III" (382.pdf) downloaded and read | 12 Dec | 382 is a partial copy of 377: one two-part code (2,300 groups, about 1865-67 by Cryptiana), not alphabetical. At the eleven numbers it gives 1255 résist..., 658 mal, 30 les, 1352 Et ses, 785 Et des, 181 Excell..., 1265 En tout..., 708 lie..., 705 Il,s,se, 549 prouve..., 552 mou,r: not this text, so not the code of the draft. Nothing on 1870 or the Empress. |
| Google Books volume feed | "tenir à Vimercati le langage", "Je saurai tenir à Vimercati", "chiffre spécial" Impératrice "baptême du feu", Napoléon III Eugénie chiffre 1859 1870 "même chiffre" | 11 Dec (lane) | The clear text in print (above); general histories; nothing on the code. A re-run on 12 Dec was refused (daily quota of the keyless feed used up), so the 11 Dec counts stand. |
| Internet Archive full text | "tenir à Vimercati le langage"; "chiffre spécial" Impératrice "baptême du feu" | 11 Dec (lane) | Bapst 1909 p. 199; *Les derniers télégrammes de l'Empire* (1871) |
| Web | "chiffre spécial" Vimercati 1859 1870; Vimercati "chiffre" 1870 Napoléon télégramme | 11 Dec (lane); 12 Dec (Google refused the automated query) | no page connects the groups with a code; Thibault Vaidy's study of the government in war (academia.edu) cites 400AP/68 and the August telegrams, with no code identification |

## Not searched

Gallica full text, HathiTrust full text, JSTOR and Persée, the DECODE database beyond what the Cyphersolver repository
holds, French cryptology journals not on the open web. The Archives nationales finding aid FRAN_IR_053754 describes
400AP/68 as telegrams of August 1870 and says nothing of the code.

## Earlier work this builds on

Code E itself: George Lasry's key (BnF NAF 11355, report of 10 Oct 2026, revised 30 Oct 2026; `../lasry_key.csv`),
Jimmy Apples' key (published 5 Oct 2026 by his statement; `../apples/key.tsv`) and Jozef Krajčovič's work on the
1859 telegrams in AN 400AP/57 (`../kjfriedo/`). All three concern April to July 1859.

## Prior solution and scope

For 2 August the clear sentence is in print and the draft–plaintext pairing was already online.
Krajčovič’s pairing came to our attention after our reading. The check uses Bapst as known plaintext.
In the sources checked we found no earlier identification of this clause with code E or assignment of
the seven probable values. The existing record of Jimmy Apples’ 1859 work is unchanged.
