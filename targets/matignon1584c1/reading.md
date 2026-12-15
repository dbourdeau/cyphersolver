# BnF fr. 15568 ff. 151r-152r — Matignon's Cipher-1, 1584 — reading (read in part)

Images: Source gallica.bnf.fr / BnF (ark:/12148/btv1b9063927n). Gallica view = folio + 8
(f. 151r = view 159 right half, f. 151v = view 160 left, f. 152r = view 160 right, endorsement f. 152v = view 161 lower panel).

Key: Tomokiyo's Matignon's Cipher-1 table (cryptiana, henryiii.htm), extended on the development lines (key.tsv).
Transcription: two independent passes for every line (texts/r_pass1, r_pass2, v_pass1, v_pass1_V16-29, v_pass2;
held-out portions arbitrated on the image, development lines by sense, see NOTES.md). Decryption: texts/decryption.txt.

Marking: plain = sure; {braces} = probable; [brackets] = restored; ‹angle brackets› = unresolved (letters as decoded).
`roy {de-Navarre}` = the code ⊖ followed by the group + # +, read as « le roy de Navarre » (probable, never spelled out).
The full marked reading, line by line, is texts/reading_marked.txt.

## Strict counts (whole letter, 70 cipher lines, 2 998 signs)

Recounted 17 Nov 2026 after review (PR #709). Sure words that differ from the decode are now marked {probable}: 23 of
them, e.g. *lailer* -> {laisser}, *siuand* -> si {quand}, *paieste* -> {majesté}, *deus* -> {d'eux}. Token count by
`scripts/count_marked.py` (one token per space-separated word; this gives 693 words where the first count gave 689).

| | words |
|---|---|
| sure | 377 |
| {probable} | 84 |
| [restored] | 2 |
| ‹unresolved› | 230 |
| total | 693 |

- **Strict rule (sure words only; probable words count as holes): 377 / 693 = 0.544.** This is the `read_share` in profile.json.
- Sure + probable + restored, given once and labelled as such: 463 / 693 = 0.668 (0.666 in the first count).
- Both figures are below Daniel's 95% bar, so the letter is **read in part**.

The unresolved words cluster in f. 151r ll. 1-4, 10-22 and f. 151v ll. 1-6, 10-27, where the transcription is weakest
(signs 6/6^, ſt/ſ, ρ/ꝩ, e/ʒ often confused) and where 6 stands for both p and m.

## Reading (sentences that hold)

- f. 151r 4-9: « … [qu'on ne doit] leur laisser prendre pied en ceste province, de sorte que je sçay de certain que si
  l'on continue [à] les prendre [en] payement, et que le roy ne se resolue de voir promptement, il y aura [en la]
  seneschaucée … où ilz se surprendront deux places … peu à peu ceste province … »
- f. 151r 11-15: « … entreprendre toutes choses … s'ilz voyoient … Sa Majesté y faire …, ilz s'y employeroient,
  me semble-il ; … il fault craindre que … »
- f. 151r 23-29: « … [le] commandement du roy, je [n']entreprins rien contre … Je luy feis response que … ceste opinion,
  mais que je ne doibs service qu'au roy seul, et si, quand le ciel et la terre se debvroient renverser sur mes
  espaules, je ne faillirois … d'entreprendre et executer les commandemens de Sa Majesté. »
- f. 151r 30-33: « … dire que j'ay … aussi qu'ilz … de rendre les villes de seuretés, au contraire ilz ont resolu de les
  … ce qu'a dict le … qu'il faudra donner … »
- f. 151v 1-9: « … la reduction d'icelles … au roy de Navarre … et bruslé … le roy voulut que justice feust faicte …
  devoit desirer … dist que si l'on ne [le] laissoit prendre ou mourir … ce prince a tousjours … à ceste heure à la
  bouche … »
- f. 151v 12-16: « … le support de telz … il seroit … le roy de Navarre le plus … il me semble que le roy doibt bien
  prendre … qu'il plaira à Sa Majesté luy laisser prendre … ce prince … »
- f. 151v 18-29: « … du tout, que s'il ne … hors de … il ne fault pas esperer … le service du roy et [le] repos …
  le sieur de … saisiz de sa maison … toutesfoys de cela il n'est rien faict … presentement je viens de recevoir
  lettres … où il me mande qu'au lieu de … ilz sont à present plus de … dans sa maison. Le sieur de la Rochefoucault est
  arrivé près du roy de Navarre, deliberé de … du tout. »
- f. 152r (held-out portion of the first test): « Le roy de Navarre m'a dict que le roy luy a [permis] de bastir au
  Boucault … pretend estre … dans ses terres … ces habitans de Bayonne … bon … faire … il faudra soubz peine les en
  faire … me semblant que c'est le plus … empeschement que l'on y puisse mettre. »

## English translation (same holes)

- f. 151r 4-9: "… [one should not] let them gain a foothold in this province, so that I know for certain that if they
  go on taking them [as] payment, and the king does not resolve to see to it promptly, there will be [in the]
  seneschalsy … where they will seize two places … little by little this province …"
- f. 151r 11-15: "… undertake all things … if they saw … His Majesty do there …, they would set about it, it seems to
  me; … it is to be feared that …"
- f. 151r 23-29: "… the king's command, I undertook nothing against … I answered him that … this opinion, but that I owe
  service to the king alone, and that, even if heaven and earth were to fall upon my shoulders, I would not fail … to
  undertake and carry out His Majesty's commands."
- f. 151r 30-33: "… say that I have … also that they … to give back the towns of surety; on the contrary they have
  resolved to … what the … said, that it will be necessary to give …"
- f. 151v 1-9: "… the reduction of them … to the king of Navarre … and burnt … the king wished justice to be done …
  ought to wish … said that if he were not allowed to take or to die … this prince has always … at this hour at the
  mouth …"
- f. 151v 12-16: "… the support of such … he would be … the king of Navarre the most … it seems to me that the king
  ought well to take … that it will please His Majesty to let him take … this prince …"
- f. 151v 18-29: "… altogether, that if he does not … outside … there is no hope … the king's service and [the] peace …
  the sieur de … seized his house … yet nothing has been done about it … I have just received letters … in which he
  tells me that instead of … they are now more than … in his house. The sieur de La Rochefoucauld has arrived at the
  king of Navarre's side, resolved to … altogether."
- f. 152r: "The king of Navarre told me that the king has [allowed] him to build at Le Boucau … claims to be … in his
  lands … these inhabitants of Bayonne … good … do … it will be necessary, under penalty, to make them … seeming to me
  that it is the greatest … hindrance that one could put there."

## Reading review (preliminary)

Grade B (coherent but raw; normalised above), by the contributor's own reader (Claude Opus 5.5 for Brice Dudout),
16 Nov 2026. Not an independent review: a second reader should check it before merge.

## Integration note (27 Nov 2026)

Counted by whole words (a word with any {}, [], ‹› or ? is a hole), the letter has 689 words: sure 373, probable 84,
restored 2, unresolved 230. The strict share is **373/689 = 0.541**, and this is now the `read_share` in profile.json.
The 377/693 above comes from `scripts/count_marked.py`, which splits a word with a restored letter (e.g. *compa[g]nies*)
and counts the outer pieces as sure. Still read in part. See NOTES.md, "Integration review of PR #709".
