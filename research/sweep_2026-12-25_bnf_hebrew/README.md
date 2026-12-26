# BnF Hebrew manuscripts sweep (25 Dec 2026)

Goal: ciphertext, above all very old, in the BnF fonds Hébreu (with Samaritain). Claude session, model claude-opus-5-6, for Daniel Bourdeau.
**Result: no new cipher found, no candidate rows** (`candidates.json` is empty). The catalogues are searched; **the images are not**: paging stopped at once
on a rate limit, so ciphers the catalogues do not mention are not excluded.

## What the catalogues hold
| Shelfmark | Date | What it is |
|---|---|---|
| Hébreu 881, 882, 1294 | c. 1600 | French and Latin in one secret alphabet derived from Hebrew letters. The only running cryptographic text either catalogue names. Already here: `targets/hebreu881-882` |
| Hébreu 603, ff. 124r-126r | 15th-16th c. (notice) | Notice: "Alphabet crypté". **Images seen: not a cipher text.** Boxed seals for the angels of the seven planets (Raphael, Gabriel, Michael, Zadkiel, Samael, Anael, Kafziel), a few drawn signs and letters each, with plain Hebrew instructions |
| Hébreu 189, f. 14v | 14th-15th c. (notice) | Notice: colophon of Simon de Provence of "caractère énigmatique". The notice prints and translates it whole: plain allusive Hebrew. Image not seen |

No enciphered text dated before 1500 is named in either catalogue.

## Searched
- **Zotenberg 1866** (Hébreu 1-1313 and Samaritain), full text, both archive.org scans (`manuscritsorien00bibl`, `manuscritsorien01zotegoog`), because the OCR differs:
  crypt-, chiffr-, secret, alphabet, énigm-, caractères/écriture inconnu(e)s, secret, mystérieux ..., magi-, amulet, talism, conjur, superstit, anagram, atbash. Only 881, 882 and 1294 are cryptographic.
  Hebrew words in the OCR are unusable, so Hebrew terms could not be searched.
- **Archives et manuscrits** (BnF's current notices, which also cover the volumes after 1313), 60-odd French and transliterated terms. Those run with every hit read, and the
  Hebrew rows they gave, are in `term_hits.json` (34 terms; `search_terms.py`). "Substitution de lettres" (10,573 loose hits) was cut at 1,478. The other terms (cryptographie, cryptographique,
  cryptogramme, alphabet secret, alphabet magique, caractères inconnus / de convention / cabalistiques, atbash, albam, temura, gematria, kabbale pratique, signes conventionnels,
  hébreu + alphabets / magie / kabbale / colophon acrostiche ...) ran on the old parser; their counts matched the site's totals except "caractères hébraïques français" (23 of 24), "hébreu chiffre" (245 of 251) and
  "hébreu cabale" (10 of 12, then listed in full).
- "Indéchiffrable" and "non déchiffré" (Hébreu 184, 245, 247, 1179, 1210) are faded, inked-over or cursive notes, not ciphers. "Codé" is "Code" shelfmarks, "chiffre" is bindings and numerals.

## Images seen
- Hébreu 603 (`btv1b107202469`), views 124-135 (ff. 117-128), ff. 124-126 enlarged.
- Hébreu 763 (`btv1b105445692`), views 30-37 (ff. 12r-15v), in the part the notice dates to the late 13th or early 14th c. (the part dated Rome 1284 is ff. 39-68): plain Hebrew commentary.

## Routes
- `archivesetmanuscrits.bnf.fr`: answers scripts. **Harness bug:** the site groups neighbouring hits from one fonds under a single heading, and `research/harness/adapters/bnf_am.py` keeps only the first of each group.
  It read 136 of 172 hits for "écriture inconnue"; reading every link gives 172. Nine of the lost rows were Hébreu 74 fragments, so the loss is not confined to other fonds.
  `sweep_2026-11-30_bnf_oriental` used this adapter and may have missed Arabe, Persan or Turc rows. The adapter is not changed here.
- `openapi.bnf.fr`: **HTTP 429** on Hébreu 763 view 38, after about 25 images at one every 2 s or slower. Stopped there, not retried. Another session may have been using the host; not checked.
- Biblissima: closed for the holidays, back on the Monday after. Gallica identifiers were taken from the BnF notices.

## Still unswept
Paging, oldest and likeliest first; none of these was opened:
| Shelfmark | Why | Gallica |
|---|---|---|
| Hébreu 633 | French prayers with "superstitious recipes"; end of the 12th c. (Zotenberg), 13th c. (BnF) | btv1b105422121 |
| Hébreu 632 | French prayers, 12th c. (Zotenberg) | btv1b105422104 |
| Hébreu 326 | 13th-14th c.; conjuration to catch a thief, f. 143r (Bohak, JSQ 13, 2006) | btv1b10541990r |
| Hébreu 763 | rest of the volume, with Abulafia letter permutations on ff. 26v-28r | btv1b105445692 |
| Hébreu 394 | "alphabet and cabalistic formulas" (Zotenberg) | btv1b10548376r |
| Hébreu 851 | amulets and kabbalistic formulas, 15th c. | btv1b10546343g |
| Hébreu 1165, ff. 154-171 | amulets and magic recipes | btv1b105452552 |
| Hébreu 1456, ff. 138 ff. | talismans and magic formulas | btv1b10549395g |
| Hébreu 1103, 1421, 1443, 1479 | magic and amulets, 17th-19th c. where dated | btv1b10545038t, btv1b10551164k, btv1b107201424, btv1b105509218 |

Also not done: colophons and flyleaves of the dated volumes (an atbash name would look like ordinary Hebrew and no notice might say so), Hebrew-language term searches, Ktiv limited to Paris,
Schwab's supplement in the *Revue des études juives*, Beit-Arié, "How Scribes Disclosed their Names in Hebrew Manuscripts" (*Studia Rosenthaliana* 38-39, 2006), and Hebrew manuscripts elsewhere in Paris.
