# Hautefort to Villeroy, Grenoble, March 1584 — BnF fr. 15567 ff. 158-161 (catalogue 2839) and fr. 15568 ff. 207-209 (2841)

Status: read in part, open avenues

The [supplementary key](key_proposals.json) lists the existing proposed replay values for each hand. Run `python f161v/replay.py --folio f158r --proposed` or `python f209v/replay.py --folio f207r --proposed` for examples. Each script applies the common values before the folio overrides. The second hand also has a shared group for 207r through 209r. The scripts still locate shape variants, corrections and exceptions by position. Brackets in these proposed outputs show expansions. The readings mark conjectures with [?word]. Without the option the scripts reproduce the original literal outputs.

The first title on 158r now reads *[?Monsieur]* because the n is [supplied](f158-enclosure.md#the-opening-title). Compare the [spelling of s and ss](double_s.md) in both hands. The new [evidence for the journey](f207r/escus.md#why-the-party-went-via-england) supports the distinction between jewels and cash but gives no amount.

[The warning on 160r](navarre.md) now reads *le roi de [Navarre] donoit au roi*. The literal n can stand as an initial. The expansion remains conjectural.

[The eleven stars](star.md) support *roi* in four first-hand passages. On 160r.5 the warning goes *au roi par le sieur de Plesis*.

[Hautefort uses *fait ouyr* twice in 1574](fait.md). This supports *fait* at four first-hand sites, including the separate figures on 160r.14.

[Two comparisons across hands](est_context.md) support 33 as *est* in four first-hand passages. The same note compares the three groups labelled 13.

[Testing code 15 against earlier names](dict_code.md#testing-15-in-the-first-hand) supports *dit* in twelve places. The title before Revol remains tentative.

The [title comparison](sieur.md) supports *sieur* for 17 in the first hand. Eleven words lose uncertainty marks. The prefix *mou* on 158r.23 remains unresolved.

The [complete French and English edition of Hautefort’s letter to Villeroy](f207-209/README.md) covers all 136 lines of Français 15568, ff. 207r–209v (#2841). The PR review of #1831 recounted 896 unmarked words in 972 minimum positions. The [currency ending](f207r/escus.md), [two closed forms of G](closed_g.md) and [code 15](dict_code.md) brought the reading to 919/972. The [three arches](arches.md) and [five p signs](x_arms.md) brought it to 927/972. The [join in entendre](entendre.md) brought it to 928/972. The [three m readings on 208v](m_forms.md) brought it to 931/972. Reading [32 as mais](mais.md) brought it to 934/972. [Pouvoit and parmi](f207v/pouvoit.md) brought it to 936/972. Reading [atendu](f208v/atendu.md) brought it to 937/972. [Both instances of quoy](quoy.md) brought it to 939/972. The [bowl in feniere](bowl.md) brought it to 940/972. The [cancellation in estoient](f208r/README.md#a-cancellation-in-estoient) brought it to 941/972. The [three plural endings](plurals.md) brought it to 944/972. [Toutesfois, il](f209r/README.md#toutesfois-il) brought it to 946/972. The [correction after cavalier](f207v/README.md#the-correction-after-cavalier) brought it to 947/972. The [triangle in préfaces](triangle_f.md), [m’a after Calignon](f207r/README.md#what-calignon-told-hautefort) and [qu’il](arches.md#the-first-sign-on-207r14) brought it to 950/972. Reading [qu’alhors](f208r/README.md#two-short-crosses) as one word gives 949/971 pending review. The document is read in part. The figures below also cover separate letters and earlier stages of work.

**Read in part** (16 Nov 2026). Reading review of ff. 161r, 160v and 207v: integration review of PR #711 (AI agent for the
maintainers, 27 Nov 2026, grade B), replacing the contributor's own; **no person has checked the work**, and no second
transcriber has read these leaves. The pre-registered test on f. 160v failed (0.787 < 0.85, the contributor's own
pre-registered bar of >= 0.85 and >= best of 200 shuffled keys + 0.30); the test on f. 207v (second hand) passed the same bar
(0.879 vs 0.536). Images: Source gallica.bnf.fr / BnF.

Read share by the strict rule (sure words only, cipher words only): f. 161r ll. 1-14 64/90 = 0.711; f. 160v ll. 1-15
50/77 = 0.649; f. 207v ll. 1-11 52/73 = 0.712 (0.726 before "venir" was marked as an emendation, review of 16 Nov). For
information only, sure + probable: 0.81, 0.88 and 0.85.

## Catalogue corrections
* 2839 is in **fr. 15567** (Gallica btv1b90639282), not fr. 15568: f. 158r = view 164 (right), f. 160r = view 166, f. 161r = view 167 (right).
* Tomokiyo assigns f. 162 and f. 194 to another cipher ("Maygnieulx's Cipher"): the Hautefort letter is ff. 158-161.
* 2841 runs beyond f. 208: view 215 = f. 207r, view 216 = f. 207v + f. 208r, view 217 = f. 208v + f. 209r, view 218 left = f. 209v,
  all cipher. f. 209v has nine more cipher lines (f. 209r ends "pl", f. 209v begins "us", completing "pl|us" under both keys); the
  faint lines below them are show-through, and f. 210r (view 218 right, foliated 210/257) is blank but for faint notes. So 2841 is
  ff. 207r-209v. Correction of our own error (27 Nov 2026): the project's reply on issue #999 said the letter ends on f. 209r, and
  `beck/README.md` (first paragraph, "confirmed that catalogue 2841 ends on 209r") and `beck/reading.md` (first paragraph, "the
  last transcribed line of the final leaf") repeat it from us; those are the contributor's files and are left as filed. Checked on
  the openapi.bnf.fr IIIF images at low resolution by the integration review of PR #1015 (AI agent, not a person).
* catalogue 2841 corrected on 2 Dec 2026 to ff. 207r-209v, views 215-218 (title, shelfmark, folio_note; decision by Daniel Bourdeau, issue #1162); its recipient left as Bellièvre until the f. 210v address is seen.
* **Recipient: Villeroy, not Bellièvre** (3 Dec 2026, on the images; decision by Daniel Bourdeau, issue #1162). Both letters carry an address to "Monsieur de Villeroy Con[seill]er du Roy en son Conseil d'Estat et premier Secret[ai]re de ses comandemens": f. 210v of fr. 15568 (2841, view 219 left) and f. 159v of fr. 15567 (2839, view 166 left). Catalogue 2839 and 2841 (`correspondents`; the 2839 title) and `profile.json` (`route`) corrected; the target's title follows. See "Addresses and f. 209v on the images" below. The writer stays Hautefort (per Omont; Tomokiyo identifies him with Jean de Bellièvre).
* ff. 207-209 are in **another hand** with different usage (+ = e there, = g on f. 158; small ʌ for both i and g; nomenclator
  signs at the head). Tomokiyo's table does not decode it as it stands; the cipher is the same (see "Second hand" below).

## Prior art
Tomokiyo (cryptiana, *French ciphers during the Reigns of Charles IX and Henry III*, henryiii.htm) reconstructs a partial
"Hautefort's Cipher" from the interlined decipherment of ff. 158, 160 and from f. 207, and gives no reading. Not in GL.htm,
the DECODE dumps, known.py, issues or PRs (searched 16 Nov 2026).

## Method (preregistered)
1. Key: Tomokiyo's table, corrected on f. 158r (lines 1-20 transcribed) and f. 160r: ∂ with curved head = m, with flat head = s;
   barred q = e, plain q = t; ɷ = o; dotted ſ = n; ꝭ, A = s; 2 = n; ɼ = u; small ʌ = i; Ձ = y. Codes 14, 15, 17 open.
   key_hand1_v3.json (frozen with PREREG-v3) also carries U = o; PREREG-v3.md does not declare it in its text, but the key file
   it hashes does (protocol/PREREG-v3.sha256).
2. Blind portion chosen by position before the leaf was looked at (f. 159r, blank, so f. 161r; f. 159v carries the address, see below), PREREG and key frozen by SHA-256,
   leaf transcribed in two passes (f161/read1.txt, read2.txt; 7 differences, all decided on the image, f161/read_final.txt).
   Both passes are by the same agent (Claude Opus 5.5), the second on different crops; they are not independent readers.
   The order of the freeze rests on file times in the contributor's folder (protocol/README.md): by the contributor's record.
3. One measurement (measure.py): share of letters covered by dictionary words of 4+ letters: **0.519** against the best of 200
   shuffled keys 0.246 (mean 0.098); thresholds fixed beforehand 0.40 and +0.20. A first metric (2+-letter words) was dropped on
   training data before any look at the portion, because shuffled keys scored as high as the real one (PREREG.md).

## Blind tests (all reported, failures included)
| Portion | PREREG | Score | Best / mean of 200 shuffled keys | Verdict |
|---|---|---|---|---|
| f. 161r ll. 1-14, 325 signs | PREREG.md (v2; thresholds 0.40 and +0.20 set by the contributor) | 0.519 | 0.246 / 0.098 | passes those thresholds, not the later pre-registered bar |
| f. 160v ll. 1-15, 330 signs | PREREG-v3.md (pre-registered bar >= 0.85 and >= best + 0.30) | 0.787 | 0.505 / 0.268 | **fails (pre-registered test failed)** |
| f. 161v, 287 measurable signs | PREREG-v4.md (∂ = m\|s resolved by the lexicon, controls alike) | not run | — | not measurable (< 300 signs) |

No fresh portion of 300 signs is left in this hand (f. 159 is the address leaf: f. 159r blank, f. 159v the address to Villeroy).

## Reading
f. 158r opens "Mõsieur de Maugiron se porte bien … la si grant peur de la venue de Monsieur de Montpensier … s'est desia retiré en
intention de n'y retourner plus". f. 161r ll. 1-14: Lesdiguières "monstra en estre fort aliené", "on se doubta des huguenots",
"occasion de se doubter de l'Espaignol et du duc de Savoie" (f161/reading_en.md). Strict read share 0.711 (sure + probable 0.81).
The f. 158r decode is in f158/decryption.txt (training material, single pass, mechanical decode with key_hand1_v3.json).
f. 160v ll. 1-15: "il n'avoit poinct de responce du duc de Savoye … ne tasche qu'a me retirer donnant esperance d'estre bientost
de retour" (f160/reading_en.md); strict read share 0.649 (sure + probable 0.88). Most probables are ∂ read m where sense wants s.

## Second hand (fr. 15568 ff. 207-209, catalogue 2841) — blind test passed at the pre-registered bar
* Opus failed on this hand (18 lines, degenerate annealing). One run of Claude Fable 5.2 (API, 16 Nov 2026) received the Gallica
  crops of ff. 207r, 208r, 208v, 209r — **never f. 207v** — and returned a sign-by-sign transcription (≈ 3,000 signs,
  f207-209/transcription_fable.txt), sign codes (f207-209/GLYPHS-hand2.md), a sign map to the first hand (f207-209/SIGN-MAP.tsv)
  and a key with a confidence per value (key_hand2.json, f207-209/KEY-JUSTIFICATION.tsv).
* Finding: **same cipher as the first hand**, not a second alphabet: about 40 signs keep their value; this hand (or the first-hand
  key) differs on c = l, G = a, th = i, v = qui; + is mostly g (some e/m by sense); new signs ^! = g, O2 = m.
* PREREG-main2.md froze key_hand2.json, the sign codes and measure_main2.py (measure_v4 generalised to x|y values) by SHA-256
  before f. 207v (chosen by position on 16 Nov, protocol/CHOIX-PORTION.md) was cropped. The key committed is the key as Fable
returned it (same SHA-256 as its KEY-PROPOSAL-MAIN2.json, protocol/README.md); the files sent are hashed in
protocol/lot15-sent-files.sha256. Method: key rebuilt from the adjacent cipher pages of the same letter and the first-hand key. The leaf was then transcribed in two passes
  (f207v/read1.txt, read2.txt; 4 doubtful shapes decided on enlarged crops; clear "Je vous diray …" excluded).
* One measurement, ll. 1-11, 318 signs: **0.879 vs best of 200 shuffled keys 0.536 (mean 0.362) → passes** (≥ 0.85 and ≥ +0.30).
  Calibration on the training pages: 0.922 vs 0.497.
* Reading (f207v/reading_en.md): an envoy of "son Altesse" (Savoy), the sieur Alexandre (governor of Villeneuve d'Asti on f. 207r),
  spends a day with Lesdiguières and, "apres plusieurs promesses et adiurations", delivers a charge from the Duke. Sure 53,
  probable 10, supplied 3, unread 8 (73 words, after marking {venir}, where v = qui is read as i, and leaving the code 15 in
"que le ‹15› personnaige" unread): strict 0.712, sure + probable 0.85 → **read in part**. Fable's reading of the training pages
  (Calignon, Ségur's journey to Germany, the Infanta of Spain) is unvalidated and not claimed here.

## Second reading (Larry Beck with ChatGPT, PR #1015, 27 Nov 2026)

Files in `beck/` (README.md, reading.md, transcription.tsv, key.tsv, amendments_207r.tsv, word_spans.tsv, hook_review.tsv,
compare.py), left as the contributor filed them. Larry Beck worked with ChatGPT (the issue #999 body names it "ChatGPT (GPT-6.2,
OpenAI)"; `beck/README.md` says "ChatGPT"), from his own photographs and the Gallica images, Tomokiyo's table and his earlier
archive; he states that ff. 207r-208r are his own work and that he had not seen PR #711 before posting his reading. Checked at
integration (AI agent for the maintainers, not a person):

- `compare.py` reproduces his figures and passes every assert (160/198 fitted word slots on f. 207r; 494/749 and 546/798 signs in
  accepted words on ff. 207v and 208r; the 14 hooked signs on Brice Dudout's `v`; the three `3 3` pairs; both page joins). On a
  Windows checkout its hash check at line 150 fails on the CRLF copy of key_hand2.json (the git blob hash is the frozen value).
- His key was not refitted after the issue: all 61 values of `beck/key.tsv` equal the key in the issue #999 body (26 Nov 18:31),
  and his 26 lines of f. 207r equal the issue's TSV. SHA-256 of `beck/key.tsv` as filed: 99f0537dc4b7d3baa27e1cf80aeac206065bf3ebaaf63a830536640bd9d35c7a
  (taken at integration, not a freeze; the issue timestamp is the only earlier record, its edit history not checked).
- Frozen-key comparison on held-out text for both keys, Brice Dudout's blind transcription of f. 207v ll. 1-11 (318 signs): his
  key and the frozen key_hand2 give the same value on 302 of 318 signs (95.0%). The 16 differences: `+` a against g (5), codes 15
  (4), 17 (2) and `&` (1) unvalued in his key, `v` qui against i (2), hm = m (1, "demanda"), `A`/J (1).
- The two transcriptions agree on 0.892 of signs on f. 207r (705/790), 0.947 on f. 207v ll. 1-11 (287/303) and 0.917 on f. 208r
  (734/800); the differences sit in look-alike shapes, which fits his statement that the transcription is his own. Of his accepted
  words that align with Brice Dudout's transcription, key_hand2 reproduces 281 of 298 (94%); only f. 207v is held out for it.
- His f. 207v ll. 12-25 is the only transcription of those lines. His reading of ff. 208v-209r is an editorial reading of Brice
  Dudout's single-pass transcription and key, as he says, not an independent one.
- Both keys come from AI work and his accepted words are fitted and settled by the model, so they count as probable: no sure word
  is added, and the read share (f. 207v 52/73 = 0.712) and the class (read in part) do not change. `beck/reading.md` is not
  registered as an `outcome.texts` entry.
- Not checked: his ff. 207r and 208r sign by sign on the images (line counts only), the zip attachments on issue #999, the 158r
  photograph he hashes, and the Beauregard and Costantino sources raised in the issue.

## f. 209v and the address on f. 210v (issue #1162, 2 Dec 2026) [contributor's report, not checked here]

The GitHub account impossiblebearclaw, in https://github.com/dbourdeau/cyphersolver/issues/1162 (2 Dec 2026, 11:38 UTC), reports
from the openapi.bnf.fr IIIF views 214-219 of fr. 15568:
- **f. 209v** (view 218 left, nine cipher lines): a transcription in the contributor's own shape labels (N20, B_BAR, D_HORN ...,
  not those of `f207-209/SIGN-MAP.tsv` or `beck/key.tsv`; no mapping and no key table given, only two SHA-256 values), the key
  output ("usaduisecomecerteinementnousau / onsoledesirerpourcestreeson / eduistroppluseprposienedi / spasseulementleretenirenbonnea /
  mitiepcausileconseruerensone / ssrequesiluenoitaseperdrecarte / lsepounoitpreualoirdesaruin / eilnous[DEL]enreuiendroittropplusgr /
  anddommaigequenousnepouuonspreuoir"), a reading continuing f. 209r l. 25 "pl|us advisé, comme certainement nous avons à le desirer,
  pour nous estre à mon advis trop plus à propos - ie ne dis pas seulement le retenir en bonne amitié, [?mais] ausi le conserver en
  son estre - que s'il venoit à se perdre; car tel se pourroit prevaloir de sa ruine [qu']il nous en reviendroit trop plus grand
  dommaige que nous ne pouvons prevoir", an English translation, and 13 = bonne, 20 = nous (four times on f. 209v).
- **f. 210v** (view 219 left, the leaf conjugate with f. 209): an upside-down address, "A Monsieur. Monsieur de Villeroy Con[seill]er
  du Roy en son Conseil d'Estat et premier Secrete[ire] de ses comandemens", with seal marks; so the recipient of 2841 would be
  Nicolas de Neufville, seigneur de Villeroy, not Pomponne de Bellièvre.
- A blind double transcription of ff. 207r-209v (136 lines, 3,996 tokens, 96.37% agreement between passes) and a test of a key
  trained on ff. 207r-208v only, on ff. 209r-209v (log-prob -2.056 per 4-gram against -4.262 ± 0.258 for 200 shuffled keys, Z = 8.56),
  described but not attached.
No credit line is given in the issue.

Seen in review (2 Dec 2026), not on the image: the key output makes French over most of its length, but the reading needs
emendations: some are marked ("[?mais]" for the *p* of l. 5 "mitiepcausi", "ss[t]re" l. 6, "pou[rr]oit" l. 7, "[qu']il" l. 8),
one is not (l. 2 "pourcestreeson|eduis" read "pour nous estre à mon advis", with *nous* inserted and *eson* read *à mon*). Not checked: the f. 209v transcription and the
f. 210v address on the images (openapi.bnf.fr was not reached from the session), the values against Beck's and Dudout's keys (no
mapping), the six-page transcription and the test (not attached). **Decision by Daniel Bourdeau, 2 Dec 2026:** the f. 209v reading
is recorded as a contributor's report; nothing is added to the readings or counts. The folios of catalogue 2841 are corrected to
ff. 207r-209v (views 215-218), which this target had already established (27 Nov 2026); the recipient stays Bellièvre in the target
and the catalogue until the f. 210v address has been seen on the image by the project. (Superseded on 3 Dec 2026: the address was seen and the recipient corrected to Villeroy; next section.)

## Addresses and f. 209v on the images (3 Dec 2026)

Checked by one AI reader (Claude, AI agent, for Daniel Bourdeau), not a person, on the BnF IIIF images fetched once each
(openapi.bnf.fr, `full/max`, 4,822 px wide): fr. 15568 (btv1b9063927n) views 218 and 219; fr. 15567 (btv1b90639282) views 165
and 166. Images kept in the session's scratch space, not committed (Source gallica.bnf.fr / BnF).

- **f. 210v (view 219, left leaf), the address of 2841: clear.** Upside down on the leaf that follows f. 209v, between two
  seal marks, in an ordinary secretary hand: "A Monsieur. / Monsieur de Villeroy Con[seill]er du Roy / en son Conseil d'Estat et
  premier / Secret[ai]re de ses comandements". impossiblebearclaw's reading in issue #1162 is right, letter for letter but for
  his expansion "Secrete[ire]" (the form is a superscript abbreviation). The seal marks show through on f. 210r (view 218 right) at
  the same place, so the address is on the leaf foliated 210, the one after the cipher; whether it is conjugate with f. 209 cannot be
  seen on the images. The right page of view 219 is f. 211r, an Italian letter in another hand, which opens on its own leaf.
- **f. 159v (view 166, left leaf), the address of 2839: the same address.** Upside down, partly in the gutter: "A Monsieur /
  [Monsie]ur de Villeroy Con[seill]er du Roy / [en son] Conseil d'Estat et premier / [Secretai]re de ses comandemens", with seal marks.
  Not in the issue; seen while checking whether 2839 had an address. f. 159r (view 165 right) is blank but for show-through.
- **Decision (Daniel Bourdeau, 3 Dec 2026, issue #1162): the recipient is decided on the addresses.** Both letters go to Nicolas
  de Neufville, seigneur de Villeroy, secrétaire d'État; Pomponne de Bellièvre, the recipient given by the catalogue since 15 Nov
  2026, is not named on either leaf. Corrected in the title, the catalogue (2839, 2841) and `profile.json`. Credit: impossiblebearclaw
  for the f. 210v address.
- **f. 160r opens with its own salutation** in clear, "Monsieur, Je receu seulement hyer la depesche qu'il vous a pleu me f[aire] du
  ... de ce moys ...", before its cipher: ff. 158-159 (with the address on f. 159v) and ff. 160-161 may be two letters rather than
  one. Not settled here; noted for whoever works ff. 158-161 (Remaining gaps).
- **f. 209v (view 218 left), the nine cipher lines.** The nine lines are there and end the letter; the rest of the page and f. 210r
  hold only show-through. The issue's transcription is in labels with no mapping to ours, so the check was line by line against
  its key output, reading the signs with `f207-209/SIGN-MAP.tsv` values (∂ read e or m, + read a as in Beck's key): counting the
  two-digit codes as one sign, the signs fit the output letters sign for letter on ll. 1, 4 and 5, and to within a sign or two on
  ll. 2 and 6-9 (cursive look-alikes, not counted closely); l. 3 was not compared. Seen on the image: **20** written four times (ll. 1, 2, 8 and 9), where the output has *nous*; **13** at the end of l. 4,
  where it has *bonne*, followed by 4 (*a*): "en bonne a|mitié"; one sign struck through in l. 8, the issue's "[DEL]"; a 3 (*p*) in
  l. 5 "mitie**p**causi", the issue's "[?mais]"; no sign for *t* in l. 6 "ss[t]re". So the emendations the issue marks are real on
  the image. One correction to our own review of 2 Dec: in l. 2, *nous* is **not inserted**: the image has 20 there ("pour 20 estre"),
  which the issue's own key output gives as "c" plus a dropped sign; the reading "pour nous estre" is the cipher's. What stays an
  emendation in l. 2 is "eson|eduis" read "à mon advis": the signs are S ∂ 5 λ | S a r H ∂, so it needs the first S read as G (*a*)
  and ∂ as *m*, the open ∂ question of the second hand (Transcription doubts). By one AI reader, without a sign-by-sign transcription
  of our own: the reading of f. 209v is **probable** as a whole, no sure word is added, and the read share and class do not change.
  A checked sign-by-sign transcription in our labels is still owed (Remaining gaps).

## The middle of the signed letter (11 Dec 2026)

The [remaining lines of ff. 160v and 161r](middle-leaves.md) name Gouvernet, Councillor Marquet, Captain Hercule, Marseille and Toulon. Laficte wrote from Carmagnola three days before this letter. His name is a probable reading on f. 161r. Every physical cipher line of the signed letter (ff. 160r–161v) now has a public transcription, in the published blocks and these additions. Earlier measured passages still have glossed positions masked, and there are conjectures in all four pages. The earlier addressed piece on ff. 158–159 remains partial.

## Espiart, Servain and Chastillon (11 Dec 2026)

The [eighteen cipher lines on f. 160r](f160r/README.md) name Espiart, Plesis, Servain, Chastillon and Montpellier. Duplessis’s report to the king of Navarre on 20 February 1584 independently describes the Espiard affair. Code 14 fits *fait* in the Montpellier phrase here and in two clauses on f. 209r in the other hand. The letter’s 16 March 1584 dateline is confirmed by comparison to Hautefort’s 7 March letter and the receiving clerk’s docket.

## Closing passage of the first hand (11 Dec 2026)

The eleven cipher lines on f. 161v ask for the return of Huguenot artillery if the deadline for handing back the fortified towns is extended. The recto names Saluces and Carmagnola. The [edition](f161v/README.md) includes the French and English, the complete sign transcription of this passage, a replay of the first-hand key and the evidence for distinguishing the two letters.

## Another transcriber's sign values (issue #2999, alis-wq, December 2026; not checked on the images)

alis-wq reads the oval sign as *mm* in *comme* and *dommaige*; our key does not have that value. The other values named (a second oval = *m*, 7 = *x*, small *c* = *l*) agree with ours. Still asked for when the issue was closed as stale on 28 December 2026: the transcription line by line with folio and line, the sign seen in *omis* (f. 207r l. 1) and *personaige* (f. 208r l. 19), and the key table used.

## Transcription doubts

- Low bar (207r.2.22) - read: Q for e in *en dernier lieu*; checked: image, decode, transcription; [Beck’s amendment](beck/amendments_207r.tsv) agrees with the small leftward stroke. Compare 3.2 and 3.3.
- Hooked stems (207r.2.35 and 16.3) - read: g, proposed e; checked: image, decode, transcription; [comparison with all five round Z signs](f207r/README.md#two-returns-on-the-first-page). The frozen value stays unknown.

- Steep stroke before the divider (158r.23.4) - read: separate v, proposed z; checked: image, decode; compared the [hooks on lines 6 and 23](hooks.md#the-hook-before-the-divider) and checked the literal and proposed replays. The resulting *estastz* still needs correction to give *Estatz*. Keep the word conjectural.

- 161v.9.35 - read: 4; checked: image, decode; a [faint diagonal](four_stroke.md) supporting 4 in *avoir*. The [two occurrences of fauxbourz](fauxbourz.md) give the same noun with two signs for u. The [triangular f](triangle_f.md) gives *fere fere*. Two pronouns on 161v still need emendation.

- f. 160v ll. 16–23 and f. 161r ll. 15–26 - read: proposed m, roi and uncertain surname; checked: image, decode, transcription; the [middle-leaf edition](middle-leaves.md#key-evidence-and-remaining-doubts) records the repeated m-shaped value, the star as distinct from a cancellation, code 18, the first-hand lozenge and the uncertain penultimate sign of Laficte’s surname. Each was checked in the image against independent sign passes and the key.

- f. 160r - read: s/m uncertain, proposed fait; checked: image, decode, transcription; s/m (multiple lines), surplus d after *roi* (l. 4), [14] (l. 8), a stamp over the opening of l. 10, *n’esoit* across ll. 12–13, and *sebaouir* (l. 14) were compared with the images, frozen key and separate transcription passes. The [parallel after Servain](f160r/README.md#what-servain-said) now suggests *se [?fait] ouïr [?qu’il]* from the same four following signs as on 158r.18. See [all retained uncertainties](f160r/README.md#difficult-readings).

- f. 161v - read: presé, two pronouns uncertain; checked: image, decode, transcription; abbreviated or uncertain word endings (ll. 1–2, 5–6), D/8 (l. 7), and several signs in the *deffendu* clause (ll. 8–9) were checked against the BnF image, key output and independent AI passes. See the [line-specific decisions, including presé, C2 and 15](f161v/README.md#readings-to-check-against-the-images).

Listed at integration (27 Nov 2026) from the contributor's transcription headers and readings; the maintainers checked about 110 signs of view 167 and 250 of f. 207v on the image on 16 Nov, not these doubts one by one.
- ∂ with curved head against ∂ with flat head (first hand: f. 160v ll. 1-3, 11; second hand: f. 207v) - read: curved head m (D), flat head s (S) in the first hand, e in the second-hand key; checked: image, decode; arbitrated on enlarged crops by the contributor (`f160/read_final.txt` header, also ẟ with crossed head against ∂ on ll. 4, 7, 12), but the decode wants s where m is read on f. 160v (plum, emperance) and m where e is read on f. 207v (compagnie, demeurer, Monsieur): open, a reading rule to fix on glossed occurrences.
- the cross `+`, `+e`, `+m` (second hand: ff. 207r, 208r, 208v, 209r in `f207-209/transcription_fable.txt`; f. 207v written `+` throughout) - read: g for + and a for 4 in the revised rows; checked: image, decode, transcription; Fable did not tell the crosses apart by shape (`f207-209/GLYPHS-hand2.md`: `+e` 11 and `+m` 4 are context codes), the frozen g gives "apres" on f. 207v only if read a, and the transcription of f. 207r in issue #999 (larrycbeck) has one `+` where Fable has `4`, `+e`, `+` and `+m`; on Brice Dudout's blind f. 207v ll. 1-11, Larry Beck's key (PR #1015) reads `+` as a where the frozen key has g, in 5 places ("apres", "estantes"), the only letter value on which the two keys differ there: now compared in [crosses.md](f207-209/crosses.md).
- code 15 (f. 161r ll. 4, 6, 8, 9; f. 160v; f. 207v l. 1 "que le ‹15› personnaige") - read: proposed dit or dict, frozen l in hand two; checked: image, decode; the shape is not in doubt, the value is: issue #999 proposes "dit", which fits f. 207v l. 1 and, on f. 207r, "le ‹15› Calignon" and "du ‹15› Esdiguieres"; PR #1015 (Larry Beck) keeps 15 = "dit" and adds 17 = "sieur" ("dict ‹17›" at f. 208v l. 4, on Brice Dudout's transcription); see the [subsequent comparisons](dict_code.md).
- f. 207v l. 5, signs 16-31 of `beck/transcription.tsv` (PR #1015) - read: clear writing "Je vous diray ..." (view 216), not cipher; checked: image (integration review of PR #1015, low resolution), decode (his 16 labels decode to "[?]hroeriphtahtmrt", no sense), independent transcription (Brice Dudout's); the contributor's file gives 16 cipher labels there, and they sit in his 207v sign count (749); Brice Dudout's `f207v/read_final.txt` excludes the clear run. His other line lengths on ll. 1-4 and 6-11 match the image. Not corrected in his file (his data).

- bowl-shaped descending sign (f. 207v l. 23, f. 208v ll. 10 and 17, f. 209r l. 21) - read: [f](bowl.md); checked: image, decode, independent transcription; the same shape gives *fere*, *fort* and *feniere*. The S-shaped sign also labeled y on f. 209r l. 18 differs. See the [meeting passage and comparison](f208v/README.md).

- fork-headed sign with a long descending tail (f. 208v l. 18, f. 209r l. 18) - read: probable t or tt; checked: image, decode, independent transcription; the closed head gives p in *propos*, the open head fits *atendu* and *rabate*. Spelling with one or two t’s is open.
- nine groups after *particulièrement* (f. 208v l. 24) - read: unresolved; checked: image, decode, independent transcription; the middle curl and following letters could form a ligature. Most of the ink appears unstruck. The word count is unknown.

- long f-shaped sign with a hooked foot (160r.11.20, 161r.12.28, 207r.24.2, 207v.6.22, 209r.8.21 and 209r.12.28) - read: c or cc; checked: image, decode, independent transcription; the [two first-hand signs](occasion.md) occur in occasion. The four second-hand contexts give *acompaigné*, *acorda*, *occasion* and *s’accroistre*. The ordinary n in *acompaigné* has a straight stem.
- X with a shallow terminal return (208r.24.24, 208v.3.28, 208v.10.17, 209r.3.25) - read: probable p; checked: image, decode, independent transcription; compare the 32 ordinary u/v forms and one overwritten form in the [recto census](f209r/x-controls.tsv).
- f. 209r ll. 21 and 24 - read: Toutesfois and erreur; checked: image, decode, independent transcription; see the [revised comparison](f209r/README.md) and the seven contexts for double r on [207v](f207v/README.md).

## Closing leaf of catalogue 2841 (11 December 2026)

The nine rows reported by impossiblebearclaw in issue 1162 now have a [sign transcription, reading and comparison](f209v/README.md) using the existing second-hand key. Four repetitions of code 20 give *nous*. Three conjunction positions support 32 = *mais*. The manuscript supplies the t in *en son estre* and the looped lambda in *pourroit* (its rr value is supported by *guerre* on f. 207v). The final argument is that another power could take advantage of the young prince’s ruin, to France’s detriment. Comparison with the envoy’s documented proposal to Lesdiguières supports identifying the Alexandre of f. 207r as Alexandre de Constantin. A 1583 Savoyard embassy instruction, described in the Turin State Archives inventory, links Costantino’s approach to Lesdiguières with the proposed Spanish marriage. The French leaves three of 63 word positions conjectural, including 13 = *bonne*. The earlier proposed readings and checks are recorded above.

## The meeting at Romolon on f. 207r

The [edition of the opening page](f207r/README.md) identifies Romolon with Remollon and accounts for the t in the period spelling *Gapt*. The last two signs on the recto join the first on the verso to give the end of *il ala à l’ébat*. The earlier edition already read the time as about seven or eight in the morning.

## The terms offered to Lesdiguières

The [lower half of f. 207v](f207v/README.md) gives Alexandre’s offer of a cavalry or infantry command and the means to make war independently. The looped lambda gives rr in *guerres*, *guerre*, *s’arresta*, *erreur* and three conditional forms of *pouvoir*. The seven contexts correct the earlier editions of the later leaves.

## Lesdiguières’s answer and his report

On [f. 208r](f208r/README.md) Lesdiguières says he could accept nothing without the king of Navarre’s knowledge and consent. The conversation stopped there. Calignon says Lesdiguières regretted losing the opportunity to hear more and reported the approach immediately. Later in the account the captain who served as marshal of his company is probably Esprit Michel, sieur de Beauregard.

## The report from the court of Savoy (13 December 2026)

The [unmasked reading of f. 160v lines 1–15](f160v/README.md) restores passages deliberately excluded from the earlier test. The report continues across *en cele cour et* and *mande en outre*. On line 14, seven signs after 15 give *de Reuol* with two revised identifications. Revol was in touch with Villeroy in early 1584. The identification, title and several pronouns are tentative. The earlier [reading and score](f160/reading_en.md) and its [review](f160v/earlier-review.json) refer to the masked version. The [comparison of all 36 curls](f160v/README.md#which-end-curls-inward) on these lines gives *esperance*, *plus* twice and eight more word tokens with the existing key. The first comparison left the possessive in *ses parens* bracketed. The [short diamond comparison](diamonds.md) adds three words here, including *moyen*. The [hook comparison](hooks.md) adds seven more. The small crescent in *leur* brought the count to 76/92. The [seven curl checks](f160v/README.md#testing-the-short-returns) brought it to 82/92. The [line 14 comparison](f160v/README.md#line-14-at-native-resolution) brought it to 84/92. The [curved foot in *dire*](f160v/README.md#the-curved-foot-in-dire) brings it to 85/92. The seven unresolved tokens include one gap of unknown extent.

## F. 161r, lines 1–14, 13 December 2026

The [comparison of all ten b signs with the three steep hooks](f161r/README.md#the-end-of-veuz) supports *veuz* on 161r.3. The [restored passage](f161r/README.md) gives *haïr rien* and a probable parallel to the Glandaige dispute on 208v. The [rising strokes](f161r/README.md#comparing-the-same-words-in-both-hands) support g in *charge* and *Glandaige*. The [faint upright in *Carmaignole*](f161r/README.md#the-upright-in-carmaignole) gives a third g on 161r.24. The literal output retains the earlier key.

The unmasked shares (f. 160v ll. 1-15 85/92 = 0.924, f. 161r ll. 1-14 96/100 = 0.96, the profile counts of 14 Dec 2026, recounted from reading_fr.txt) are not blind: the interlinear glosses were visible, and the count is not on the strict rule (sure words only) used for the 0.649 and 0.711 above. Only the masked, pre-registered tests are unaided figures. These two passages are labelled "key recovered based on adjacent plaintext" in the profile. All the read shares in the profile count words that rest on proposed values (key_proposals.json: codes 15, 14, 17, 13, 32, 33, x, J) as read, not as holes; no separate count of those words is given. On Windows the scripts in this folder need `PYTHONUTF8=1` (several call `read_text()` without an encoding and fail under `python -I`).

## Crescents and barred signs, 13 December 2026

The [seven crescent sites](crescents.md) support c for l and C2 for f in proposed replay. A check of all 19 q and Q signs on 161r.1–6 corrects three barred Q signs in the literal transcription.

## Crosses in the report to Villeroy, 15 December 2026

The [34 cross labels](f207-209/crosses.md) in the first pass align with 23 crosses and 11 fours in the collation. The 29 crosses across all six pages use g. On 207v.2 the two forms stand together in *compagnie*. Neither +e nor +m is needed in the revised rows. The early files and keys remain unchanged. A width test alone fails on the four beside the stamp and on 209v.9.1.

The [low bar and hooked stems](f207r/README.md#two-returns-on-the-first-page) restore Larry Beck’s amendments in *en*, *escrite* and *grande*. The sign transcribed g is distinct from the cross that deciphers to g. All six literal replays and the two joins reproduce the files. Count the continuous second hand once (949 of 971), omitting its overlapping folio entries and the November trial. The first hand adds 771 of 812 across eight sections, excluding clear ⟨Je vous diray⟩ on 161r. The total is 1720 of 1783 minimum positions. Each bracketed token costs one, including [40]. This editorial measure includes proposed code values and is an upper estimate because the gaps are of unknown extent. The second hand still has four gaps on 207r, one on 207v and one on 208v. Rechecking the blotted sign in *nom*, the two z forms, plain q before *ux* and the overwritten sign in *semble-t-il* supplied no secure correction. The two name signs are distinct. Neither the shared form on 207v nor the proposal *tout* at 208v.24 establishes the missing words.

## Six words more on ff. 158r and 160v (29 December 2026)

Brice Dudout, with Claude agents, went back to the native Gallica scans (views 164 and 167) for the bracketed words of minimumnz's edition. The list of holes was hashed before the images were opened. A second reader (AI agent) saw crops only, without key or reading.

| Place | Word | What closes it |
| --- | --- | --- |
| 158r.6 | *Neantmoins* | a dark Π (o) inserted above the line, caret between D and H, missing from the transcription; second reader: "sure" |
| 158r.8 | *d'Alivee* | the signs give d a l i u e e, and the gloss agrees; the person is not identified |
| 158r.17 | *Ruzé* | r u z e with the steep hook of *seulz* eight signs before; second reader: "sure"; the identity stays open |
| 158r.22-23 | *Estastz* | gloss d e s e s t, a s t; the writer has one s too many |
| 160v.10 | *Mande* | gloss m a n d e over the word |
| 160v.11-12 | *avoint* | signs a u o i n t, gloss o i n t |

F. 158r now has 203 of 213 words (0.953) and f. 160v ll. 1-15 has 87 of 92 (0.946). The words *son* or *mon* on 160v.14 stay open: the gloss reads *son*, the sign has the closed foot of m. On 160v ll. 16-23 nothing was gained: code 18 has no value and the signs of the other two words are clear. The totals become 777 of 812 for the first hand and 1726 of 1783 in all. The paragraph above gives the count of 15 December.

## Remaining gaps

- F. 161r line 8 after *sieur de*, compare the clear interruption on 207v.5. The missing name and the role of the isolated s remain uncertain. See [the comparison](f161r/README.md). - blocker: open-codes

- F. 160v lines 1–15, especially the group after *retour* on line 10 and the title on line 14 — blocker: open-codes. See [the comparison](f160v/README.md). Check the reference to Revol against BnF fr. 16911.

- ff. 207r–209v have a continuous reading. Six gaps and 16 conjectural words remain, including the interruption after Monsieur de on f. 207v.5–6. [Edition and remaining gaps](f207-209/README.md) - blocker: open-codes; the f. 207v interruption (exceptional signs of unknown extent) and the nine structurally different groups at f. 208v l. 24 are not read; the conjectural words rest on proposed codes 13, 14, 15, 16, 32, 33
- f. 209v now has a nine-line transcription in the project’s notation. Code 13 and the sign after *avons* remain open. See [the edition and controls](f209v/README.md). - blocker: open-codes; code 13 and the sign after avons have too few occurrences to fix a value

- First hand: the 26 cipher lines on f. 158r and the 11 on f. 158v now have sign transcriptions and partial readings. The [comparison of P2 with the other hand](f158-enclosure.md#maugiron-does-everything-he-can) suggests *tout* after 14 on line 4. A [forked sign](f158-enclosure.md#the-word-across-lines-24-and-25) suggests *nette* across lines 24–25. On 158v.8 the [diamond comparison](diamonds.md) supports *Moyrenc*, probably Moirans. The keeper of Château-Dauphin, the identity of [Ruzé](hooks.md) on f. 158r l. 17 and the company clause at ll. 24–25 remain open. With the four blocks on ff. 160r–161v and the earlier measured material, there is a public transcription for every physical cipher line of catalogue 2839. See [the addressed letter](f158-enclosure.md). - blocker: open-codes; the open names and the company clause rest on codes 14, 15, 17, 32, 33 and uncertain signs, still workable against the interlined glosses

- ff. 158–161: f. 160r mentions another enclosed cipher and f. 161v has its own subscription. The identity of the enclosed piece is still open. See [the facing address and salutation](f161v/README.md#the-preceding-page-and-the-date). - blocker: workable; to be settled on the images, the clear passages and the other leaves of the volume
- The contemporary interlined glosses on ff. 158, 160, 161 (masked in the measured portions) - blocker: workable; to be transcribed, they are partial plaintext for the key
- The title before Revol on 160v.14 and the head-of-letter groups on 207r remain open. Compare [15](dict_code.md), [17](sieur.md) and [the star](star.md) in their other contexts. - blocker: open-codes
- The two ∂ forms (m, s) - blocker: workable; a reading rule, to be fixed on glossed occurrences, not an illegible scan

## Escalation

- [x] siblings: Tomokiyo assigns f. 207 of fr. 15568 to this cipher; ff. 207-209 worked as the second hand (same cipher, test passed); f. 162 / f. 194 are Maygnieulx's Cipher, not this one
- [x] clear-pages: The address leaves have been checked and the glosses identified as partial. the restored passages on 160v and 161r use visible glosses. A complete separate transcription of the interlinear glosses is still missing.
- [x] known-keys: Tomokiyo's partial table (cryptiana henryiii.htm) used as the starting key and credited
- [n/a] print: no printed edition or decipherment of these letters found (Omont's catalogue lists them; Tomokiyo gives no reading)
- [x] key-rebuild: key corrected on f. 158r and f. 160r (first hand) and rebuilt for the second hand; tested blind on f. 161r, f. 160v, f. 207v
- [x] retry (images, 3 Dec 2026): the addresses on f. 159v and f. 210v and the nine lines of f. 209v seen on the BnF IIIF images (recipient corrected to Villeroy; f. 209v reading probable)
- [ ] retry: no fresh first-hand portion of 300 signs is left for another pre-registered test; the rest of the reading continues on the workable pieces above
