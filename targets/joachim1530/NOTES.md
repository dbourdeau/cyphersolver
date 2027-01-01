# Passano to Francis I on Wolsey's goods and Henry VIII's money, London, 5 March 1530

Status: read — the whole cipher, from a fuller contemporary copy found on 27 Dec 2026 and read on the 28th (BnF Français 3014 f. 80r-v): 1,870 signs, 423 words, 404 of them sure (95.5%); 16 words carry one letter changed by hand and 3 code signs rest on the sense.
Key state: recovered (28 signs for letters and doubled letters, 6 code signs, 3 of these met once each).
Method: key recovered from ciphertext-only (23 Sept 2026, from the shorter copy), then applied to the fuller one.

The folder began with the eighteenth-century copy in Clairambault 331, whose copyist left out "une page 3 lignes en chiffre". The missing
page is in Français 3014. The files of record are now in `fr3014/`; everything outside it belongs to the September work.

## The fuller copy, 28 December 2026

**Where it is.** BnF Français 3014, ff. 78r-81v ([Gallica, views 122-129](https://gallica.bnf.fr/ark:/12148/btv1b90599366/f126.item)), item 34
of the volume. The cipher is on f. 80r (view 126: the account, then seven lines) and f. 80v (view 127: twenty-five lines). It came up in the
Voynich provenance session's scan of the CoMMA corpus on 27 Dec 2026 and was passed to the by-products sweep (`research/voynich_byproducts_2026-12-27/`).

**What it is.** The sender's own copy, made for the Grand Master, Montmorency. The back (f. 81v) says: "Copia della l[ette]ra alla M[aes]ta
Chr[istianissi]ma de V. con la gionta del XV. Mandata a Mons[ignor] Ill[ustrissi]mo Gran M[aest]ro." F. 81r opens "L'original di questa el soprascritto
giorno per la posta ordinaria a V. M.ta fu inviato".

**The date is 5 March 1530, not 15 March.** The letter closes "Da Londra el V marzo MDXXX" (f. 80v) and says its last was of the 3rd (f. 78r).
The added page (f. 81r, all in clear) is dated "Londra el XV marcio MDXXX". The Clairambault heading and the BnF catalogue give the letter the
date of the addition. Bourrilly 1905 has it right: "J.-J. de Passano à François Ier, 5-15 mars ... B. N., fr. 3014, f. 78-81".

**What the rest says** (`fr3014/reading.md`, `fr3014/english.md`). Henry VIII took over Wolsey's French pension and will grant it back to pay
his debts. Wolsey secretly tells the envoy that Henry has little money put by, wants peace with France, has grown greedy for money and will not spend it
on a war with Francis, and that Francis should trust the Emperor little. Passano asks that this be kept most secret. He then says of Henry's reported
plan (Langey will have told the King of it) to name trusted lords who can raise men in the counties when needed, that it is not to attack but against risings, or a foreign attack through Scotland or some other way.

**The key.** The September alphabet was applied unchanged to the 1,469 new signs (`fr3014/heldout.py`): 1,403 (95.5%) keep their value, and 18 more are the
sign `T`, which is ss and not s. The text reads as Italian at once. The key had to be corrected in two places and extended in others:

- `9` without a dot is **e**, not o. The two values had been mixed because `9` with a missing dot also stands for t.
- `T` is **ss**, not s: *esso*, *cossi*, *assai*.
- New signs: `a` = x (*maxime, externa, excogitando*), `c` = z (*mezo*), `G` = tt (*detto*), `O+` = rr (*Angliterra, guerra*).
- Code signs met more than once: `D` = Cardinale (7 times), `Q1` = el Re (5), `S2` = Re (4: *questo serenissimo Re*). In September they were open.
- Code signs met once, so by the sense only: `S8` = Imperatore, `Q4` = pace, `Qs` = guerra. *Papa*, *amicitia* and *arme* are not excluded.

**The September doubts are settled.** Ten of the 13 letters then changed by hand in the account are written correctly on this copy
(*quanto, si dice, pervenuti, intrate, de casa, abadia, rebatuti, insieme, assignati, circa*); *magesta*, *Vinchiestri* and *sancto* lack the dot here too. *Parutite* is *partite* broken at the line end. *De so* is *d'esso*. *Dese* is not "ten" but *d'esse*: "less 3,000 scudi of those
revenues, assigned to the Cardinal together with York". The sum is three joined strokes, like an m, with M over a bar: III thousand is the likely reading, not a sure
one (September left it open). It agrees with the settlement of February 1530, a pension of 1,000 marks out of Winchester:
at 4s. 8d. the crown (the rate in *Letters and Papers* IV no. 6271, 13 March 1530) 1,000 marks are 2,857 crowns. (The pension is from a search
result quoting the calendar; its page was not opened.)

**Checks.** Two readings of the 32 new lines were made apart, the second by a separate agent that had only the images and a list of sign names:
1,466 of 1,469 signs agree (99.8%; 1,465 before the point settled below); the rest are the letters *se* at the edge of f. 80v line 13, which lay outside its strip, and one spot above an x
that it doubted itself (`fr3014/compare_readings.py`). One disagreement (*excogitando*, dot or no dot) was settled on the enlarged scan for the second
reader. The account (14 lines) was read once here, beside the September reading. `fr3014/check_reading.py`: the 1,989 letters of the reading are those of
the decode. Key replay: 404 of 420 words exact, 16 marked, none unmarked.

**Who read it before.** Nobody found. Bourrilly, *Guillaume du Bellay* (1905), cites the letter for the Paris faculty's verdict and says nothing of a
cipher. *Letters and Papers, Henry VIII* IV, 2-15 March and 16-29 March 1530 (pages read on British History Online), has no entry for it. Tomokiyo's page on Francis I's
ciphers lists only the Clairambault copy, as undeciphered. A web search on the shelfmark gave nothing. Le Grand 1688 was not searched for this letter. A separate reviewer checked the page against these files on 28 Dec 2026; its corrections are in.

**Siblings.** Passano to the French court, 2 April 1530, Français 3019 ff. 126-127, same hand: in clear on the pages seen (126v, 127r). A letter of 27-29 March that
Bourrilly cites at "fr. 3126 f. 106-109" was not found: the BnF catalogue gives that volume papers of 1549-54, so the number is doubtful.

## Result, 23 September 2026 (the Clairambault copy; superseded above where they differ)

The 22 September negative was overturned by re-transcription. Dots distinguish plaintext letters: `3=i / 3d=d`, `7=o / 7d=p`, `8=i / 8d=q`, `9=o / 9d=t`, and `S=a / Sd=g`. Straight strokes (`1`, `1d`) were separated from curved `2`, `2d`. A many-to-one substitution search on this inventory immediately gave connected Italian. The account lists ready cash, credits, one year's revenues, baghe (probably jewels/rings), gold and silver vessels, and household furnishings; its last passage names Winchester, St Albans and York.

The formerly “clear in summa” is actually cipher `1 m S m m`, followed by `7`: **un anno**. It belongs in the ciphertext. The old 402-token transcription and the final 402-token transcription are not the same sign inventory; the fresh dotted transcription initially had 397 tokens, to which these five were added. There are sixteen physical cipher lines, grouped into nine provisional transcription blocks, **not nine cipher lines or nine independent accounts**. The actual structure is an introduction, six short listed items and a longer final passage, with seven right-margin entries.

`READING.md` gives every surviving line in Italian, cautious English sense, the clear sums, all residual problems, and the unavailable continuation. `key.json` supplies the inferred alphabet and each local emendation. `decode.py` creates literal and edited readings plus a 402-row token audit. No historical key or parallel decipherment has been found.

## Source and identification

BnF Clairambault 331, f. 156r–157v, [Gallica btv1b9000761d](https://gallica.bnf.fr/ark:/12148/btv1b9000761d), digital canvases f148–f150 (two facing pages per canvas). The surviving cipher is f. 157r–v, f149 right and f150 left. The copy's heading dates the royal letter and accompanying Grand Master's letter 15 March 1530. Attribution to Giovan Gioacchino da Passano (Jean Joachim, sieur de Vaux) follows the existing identification and London diplomatic context; it is not a newly decrypted signature. The royal letter addresses Francis I. The cipher account occurs before the valediction and the second letter.

The preceding clear text discusses recovering payments and quittances from Cardinal Wolsey, including May and November 1528 and May 1529 and 12,500 scudi. This context was known before the attack, but is not a parallel plaintext. The new account reading identifies a different subject: the disposition of goods and revenues, not merely the French instalment schedule.

The marginal source reference appears **Vol. 79, fol. 78**, correcting the earlier notes' “70”; its present shelfmark is unverified. After the account the copyist explicitly says a page and three lines in cipher follow, then resumes clear Italian. This is an omission in the historical copy, not a technical image-access problem.

## Prior work and contamination

The user's candidate and the 22 September research identified Tomokiyo's Francis I page as listing this passage undeciphered. There is no identified DECODE record and no matching key or published decipherment in the local material. On 23 September Cryptiana returned HTTP 503 and the Gallica viewer failed in the web text tool; the previously downloaded Gallica images were inspected directly. Searches for the shelfmark, Passano, Wolsey and recovered wording did not locate a parallel text. This supports “no prior reading found,” not a categorical novelty claim.

The related Passano dispatch in Le Grand III p. 412 and *Letters and Papers Henry VIII* IV no. 6307 is dated **4 April 1530**. It is not the plaintext of this March account. A post-solution lexical check in OVI/CNR's AGLIO confirms regional `dese` = ten, but the financial sentence remains uncertain. No target plaintext was imported from that source.

## Attack history and verification

1. The previous session transcribed 402 proposed signs as 20 classes; substitution, language variants, null/space hypotheses and many-to-one searches failed. Its positive and noisy controls worked, but random corruption could not exclude systematic merging of dotted signs. The old transcription and scripts remain as evidence of this failed route.
2. Fresh inspection produced `ciphertext_dotted.txt`, 397 tokens, 28 types. `recheck/search.cjs` uses a seeded incremental four-gram annealer, the shared `it-cinquecento` model and a frequency-divergence penalty. 100 restarts × 100,000 iterations gave connected text from random keys. Without the penalty the model preferred repeated `i`, a failed preliminary trial. The merged-sign trial still yielded distorted text. Saved result files retain both principal outputs.
3. Manual extension supplied `1d=b`, `n=m`, `T=s`, and identified three unsolved rare signs. Image checking led to 13 local contextual emendations, mostly missing/displaced dots. These are exposed rather than silently baked into the alphabet. `Rebatuti`, not `restituti`, is the supported reading. The cipher phrase `un anno` was recovered from the passage previously called clear.
4. The final inventory has 402 tokens, 28 aliases, IC 0.0602 (measured by `_check_profile.py --measure`). 395 tokens have inferred letter values; 386 read coherently under the conservative editorial audit. Internal checks are repeated words, connected Italian on both sides, three place names, accounting vocabulary, and the sum of the right-margin numeral components: 150+50+60+20+250+200+20=750. Numerical multipliers and the inline stacked notation remain qualified. No independent contemporary key is claimed.

## Reproduction

From the repository root:

```
python targets/joachim1530/decode.py
python docs/_check_profile.py --measure targets/joachim1530/ciphertext_rechecked.txt
python docs/_check_profile.py joachim1530
```

For the breakthrough run:

```
python targets/joachim1530/recheck/prepare.py
node targets/joachim1530/recheck/search.cjs dotted 100 100000 2351
```

The search deliberately uses the pre-breakthrough 397-token transcription without manual corrections. The final decoder uses the 402-token inventory. The model binary is regenerated, not committed. Full images are in the shared `gallica_331/` cache; the site includes credited crops of both cipher pages.

## 30 Sept 2026: context readings for the quotation list

George Lasry found the quotation (entries joined by "..." over the margin sums and the rare signs) too gappy. On
the Gallica native (gallica_331/f149_cipher_native.jpg, f150_cipher_native.jpg) the margin sums read CL, L, LX, XX,
CCL, CC and XX, each with a raised 9-like sign taken as m (thousands; the foot total is DCCL under M). [D] is taken
as [Cardinale] (four masculine-person places; "al deto [D]" echoes the clear "el predetto Cardinale" above the
cipher; Winchester, St Albans and York are Wolsey's benefices) and [Q] as [il Re] (the receiver: the XX that "havera
[Q] per ano" is part of the DCCL that came to "questo [S2]"). [S2] stays open between a royal title and "Signor".
All grade I, in square brackets, not key values; coverage figures unchanged. Details in READING.md; the page now
prints the introduction and the six entries as one continuous passage.

## Decrypt audit, 16 Nov 2026

`research/decrypt_audit/` applies the `alphabet` of `key.json` to `ciphertext_rechecked.txt` and compares the letters with
`clair331_reading.md`: 27 of 98 compared words depart (28%). Checked here sign by sign against `reading_literal.txt` and
`reading_emended.txt`. Nothing was changed; the figure after is the same.

Causes found:

- Clear material in the reading (8 places): the margin sums, which are in clear in the manuscript, are printed inside the
  running text ("circa DCCCᵐ scuti", "contanti CLᵐ scuti", ... and the closing "Somma: M DCCL scuti"), with "[m/m notation]
  scuti". The script takes them for letters the key does not give. Nothing wrong.
- The 13 local emendations, not marked in the reading: the alphabet alone gives `reading_literal.txt`; `clair331_reading.md`
  prints `reading_emended.txt`. The 13 changed letters are listed by line and position in `key.json` (`emendations`) and in
  `reading_tokens.tsv`, and READING.md says so, but in `clair331_reading.md` none is bracketed and its header says "letters
  are the decode's". The words: magesta (mageso-a), quanto (quano-o), si (or), pervenuti (pervenbti), intrate (intrgte),
  de casa (df), Vinchiestri (Vinchieso-ri), abadia (abaiia), sancto (sancoo), rebatuti (rebgtuti), insieme (insdeme),
  asignati (asiana-ti), circa (cdrca). The script reads only the alphabet, not the position list, so all 13 show as departures.
- One more letter change, stated but not bracketed: "partite" for the decode's "parutite" (said in the header of
  `clair331_reading.md`; READING.md prints "par[u?]tite").

Apart from these 14 letters and the clear sums, `clair331_reading.md` is letter for letter `reading_emended.txt` (u/v folded;
[S2], [D], [Q] kept). No key value is missing from `key.json`. Whether the 13 emended letters and "partite" should carry
brackets in `clair331_reading.md` is left to the audit's central decision. The dots themselves were not re-checked on the images.

Marked on 16 Nov 2026. In `clair331_reading.md` the 13 emended letters of `key.json` are now each in [ ] inside their word
(mages[t]a, quan[t]o, [s]i, perven[u]ti, intr[a]te, d[e] casa, Vinchies[t]ri, aba[d]ia, sanc[t]o, reb[a]tuti, ins[i]eme,
asi[g]nati, c[i]rca) and "partite" is printed "[partite]" (the whole word, since the change is a letter left out). 14 places,
no letter of the text changed. Header: "letters are the decode's ... except partite" now says the letters are those of
`reading_emended.txt`, with the 13 emendations in [ ]. READING.md and `reading_emended.txt` were not changed: they state the
emendations in their own way. The page was not changed: the header it shows is in a generated block and follows the file at
the next build; the quotation in its section on the reading comes from READING.md. The audit script now gives 16 of 97 words
(the clear sums). `v2_score.py` hole rate: 0.092 before, 0.208 after, because it counts each word holding a bracketed letter
as a hole. `read_share` (0.91) and the class in the profile were not changed.

## Key replay (1 Dec 2026)

`replay.py` lets `python docs/_replay.py joachim1530` apply the alphabet of `key.json` to `ciphertext_rechecked.txt`
(decode.py's literal rule, `reading_literal.txt`) and compare the result with `clair331_reading.md`. key.json's 13
local emendations are not applied, so they show against the reading's own [x] marks. The account is one run; the clear
margin sums (DCCCᵐ scuti ..., the Somma line) carry no sign and are left out of the reading; `[D]`, `[Q]`, `[S2]` are
open codes on the key's side and holes on the reading's. Words are counted over the reading.

Of 87 reading words, 74 are exactly the alphabet's output (85.1%) and the other 13 differ with a mark: the 13
emendations of key.json (mages[t]a, quan[t]o, [s]i, perven[u]ti, intr[a]te, d[e], Vinchies[t]ri, aba[d]ia, sanc[t]o,
reb[a]tuti, ins[i]eme, asi[g]nati, c[i]rca) and [partite] for the copy's *parutite*; 7 units are the open codes D, Q
and S2. Units: 381 of 395 valued signs exact (96.5%), 14 marked. None differ without a mark, so no bracket was added:
the 16 Nov marking already covers every difference. The check is weak: the alphabet was recovered from this same
ciphertext, with no outside key.

## A second reading of f. 80v, lines 1-10 (1 January 2027)

Flesh n Code (GitHub AlexnCynthia) had AI chats copy and solve the first ten cipher lines of f. 80v from the picture on our page ([issue #5927](https://github.com/dbourdeau/cyphersolver/issues/5927)). By their account the chats did not see our page, key or reading before. These lines are not in the Clairambault copy, so the earlier check (#1957) did not cover them.

- By script: all 462 signs and all 102 words are the same as in `fr3014/ciphertext.txt` and `fr3014/reading.md`.
- The base signs agreed at once. Eight dots differed at first and were settled on a second look, after their key had pointed to the places.
- The crossed Q (line 2) came out as *pace* again and S2 (line 6) as *Re*, both from the sense. That does not make them sure; the crossed Q stays a hole.

This is a second reading by an AI, not a check by a person. The image was not opened again here.

## Transcription doubts

- f. 80v line 14, dot over the 9 of *excogitando* - read: no dot; checked: image (enlarged), two readings, decode
- f. 80v line 14, spot above the x of *denari* (L8) - read: plain x; checked: image, two readings, decode
- f. 80v line 16, last sign at the edge - read: 7; checked: image (enlarged), two readings, decode

## Remaining gaps

- the sum on f. 80r line 11, three joined strokes under M, read as III thousand - blocker: too-short
- `S8` (once, "al poco fidarse del ..."), read as Imperatore - blocker: no-key-material
- `Q4` (once, "gli piace la ... com vostra magesta"), read as pace - blocker: no-key-material
- `Qs` (once, "levare gente de ..."), read as guerra - blocker: no-key-material

## Escalation

28 Dec 2026: the page the Clairambault copyist left out was found and read; the lines below are the September steps.

- [x] siblings: reopened manuscript f. 149, Gallica f141; its Greek/geometric inventory is different. Its heading/body dating is inconsistent. It does not supply this account's key. Neighbouring clear material is not a decipherment.
- [x] clear-pages: the full f148–f150 opening was inspected. After the account are a declared omission, valediction and accompanying clear letter, not a plaintext of the account.
- [x] known-keys: the existing comparison with Ferrara Passano/Sormano material, fr. 3096, yielded no matching inventory. No historical key for this London account was located. The account alphabet is now reconstructed explicitly.
- [x] print: checked local Le Grand/Letters and Papers research and verified no. 6307's April date. Shelfmark, correspondent and wording searches yielded no parallel. Cryptiana was unavailable on recheck; no fresh full-site search is claimed.
- [x] key-rebuild: dotted transcription, seeded many-to-one annealing, repeated-context key extension, complete image checking, all 16 lines decoded, un anno restored.
- [x] retry: all rare signs and awkward transitions reread. D, Q, S2, so and dese remain explicit and uncounted; further expansion requires outside evidence. The omitted continuation cannot be attacked from this copy.

## Writeup outcome

The **surviving account** meets the repository's >=95% read bar with a partial key. This is not “whole original letter decrypted”; the absent continuation is prominently excluded from the percentage. No DECODE correction is sent because no record has been identified. Catalogue item 281 is removed from the open list and the old negative superseded; the failed evidence is preserved.
