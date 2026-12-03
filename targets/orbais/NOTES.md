# BnF fr. 3413 no. 62 — letter to the abbé d'Orbais (Rome, 23 August [1589])

Status: in progress. no. 62 read 23 Oct 2026 (clear text transcribed, cipher runs in place: texts/no62_reading.md); site page and ledgers not yet updated.

**22 Oct 2026, reading audit** (George Lasry's test: can sentences be built and translated?): texts/no62_decryption.md is one line per cipher group and the letter's clear text is not transcribed, so the runs stand as isolated words and no sentence can be built: no. 62 is *decoded, not read*. Class read in part -> not read, method -> not solved, fraction_read 0.824 -> 0 (75/91 signs read as sense, withdrawn as a reading figure).

**23 Oct 2026, re-read (REREAD_BRIEF batch b31, Claude Opus 5.5).** Gallica views 259-262 fetched at full resolution;
the clear text of ff. 126r-127r transcribed for the first time and the fourteen cipher runs set in their clauses:
`texts/no62_reading.md` (+ `_en.md`, `_reread_log.md`). The letter is signed *Baron* on f. 126v (the postscript on f. 127r
is in his name, apologising for Cassin's fever). C and V2 retried in full context, still unread. Reading body 0.882 plain
(45/51), 1.0 explicit holes; look-alike letters 0. **no. 62 decoded, not read -> read (B)**; class -> read in part,
method -> read with known key, fraction_read 0 -> 1.

Catalogue item: "Letter to the abbé d'Orbais, with three loose keys in the volume" (Gallica `btv1b52510705j`).

## The letter

- ff. 126r–127r (canvases 259–261), address on f. 127v (canvas 262): "A Monsieur / Monsieur l'Abbé d'Orbais Con[seill]er
  au Conseil estably a Paris pour la S[ain]te Union / A Paris". The abbé d'Orbais is Jean de Piles, the League's envoy to Rome
  in 1589.
- The letter is **almost entirely in clear**. It is dated "du lieu que vous sçavez ce xxiij d'Aoust" and written from Rome,
  by a secretary of Cardinal Pellevé. It carries the news of Henri III's death. A courier from Spain passed through Lyon
  on the 12th. A courier from the Grand Duke of Tuscany arrived on the 20th. The Duke of Lorraine's letter from
  "le s. Bardin, son agent à Paris", dated 8 August, says: "le Roy a esté tué, et c'est le Roy de Navarre qui l'a faict faire;
  l'on a proclamé Roy à Paris Mons. le Cardinal de Bourbon"...
- There are about 10 short cipher groups, roughly 90 signs in all, including the writer's own name at the signature.
- The writer apologises that Cassin, "son aisné de mesme charge", is ill: "Mons. [Cassin] detenu d'une fiebvre dès il y a
  quinze jours". So the writer is Cassin's junior colleague in Pellevé's household.

## The three bound keys: none fits

| no. | folio (canvas) | what it is | test on no. 62 |
|---|---|---|---|
| 53 | f. 109 (227) | Numeric French key: letters → 2-digit numbers, nomenclator 1–99 (Tomokiyo: = Nevers collection no. 42) | No. The letter has no numbers. |
| 61 | f. 125 (257) | Italian key (Savoy/Piedmont: Birago, Saluzzo, Carmagnola…), symbol alphabet, nomenclator 80–204 | No. Its alphabet does not give c-a-s-i-n, and has no W, ÷ or ◻ in those values. |
| 69 | ff. 137–138 (281–284) | French League key: place-name nomenclator 1–171 plus boxed numbers, symbol alphabet written sideways on f. 138 | No. Here ◻ = e, there is no W, and "Cassin" does not come out. |

## The cipher: Tomokiyo's "Nevers-Piles" alphabet

Tomokiyo (cryptiana `nevers.htm`, section BnF fr. 3413) already said that no. 62 "appears to employ the Nevers-Piles
Cipher, which reveals the name of Mons. Cassin". His partial table was reconstructed from fr. 3612 f. 9, which is not digitised.
A copy is in `NeversPiles.png`. It confirms these readings:

- "Mons. **W V ÷ 9 ◻**" = **Cassin** (W=c, V=a, ÷=s, 9=i, ◻=n).

These readings are new (cribs from context, all mutually consistent):

- "Il ne fault oublier [Θ v] **b ⊡ m ooo Θ W 8 φ tt ◻** que vous sçavez pour beaucoup de raisons" = **la protection**.
  So b=p, ⊡ (dotted square)=r, m=o, ooo=t, Θ (crossed tt)=e, 8=t, φ=i, tt=o, ◻ (plain square)=n.
- "Maintenant que vous serez à **ɔ tt ÷ ooo ⊡ Θ** [na æ η ◻ Θ] si l'histoire est vraye" = **vostre** (ɔ=v). The next group
  ends -gne (η=g), for example "…aigne". "Champaigne" is only a guess; Orbais is in Champagne.
- Signature: "vostre treshumble servit[eu]r **2 V ⊡ m ħ** p[rese]nte ses treshumbles recommandations": b-a-r-o-? (2=b as in
  the key). The name is probably **Baron** or Barot. The annealer also lands on "baron" in every run.

## Sign values from fr. 4715 f. 2 (same cipher, decipherment written ABOVE each cipher line)

Aligned word by word:

- line 1: "[jay] receu vre" = ʃ ⊡ θ 8 y ɔ b ⊡ x̶
- line 2: "encores … nouveles de … qui … madame" = θ H W ce m x̶ ÷ … ◻ ce ◻′ φ x̶ + y ÷ · 1 · ε · ∇ − 7 ɔ x y
- line 3: "aurez subiect d'estre satisf[aict] de nous … Je loue Dieu … aultant de content"
  = ω ɔ m θ Δ · ÷ b z g θ W ꝏ · 7 θ q δ m x̶ · q v δ 9 q … 1 · H ce ɔ ÷ … + ce ɔ θ · 3 ẋ θ ɔ … ω φ + δ − ◻ ꝏ · 1 · 8 ce ◻ δ y ◻ ꝏ
- line 4: "monde" = ∇ ce ◻ 7 θ; "desiré" = 7 θ q 9 m y; "bien" = z 9 θ ◻; "home" = 4 ce ÿ y
- later: "chacun" = W 4 v 8 ɔ ◻

This confirms Tomokiyo's 4=h, 3=d, 8=c, 1=de, ε=qui, ∇=m, +=l, φ=u/v, y=e, and adds 7=d, z=b, H=n, δ=t, q=s, g=i, ẋ (dotted x)=i.
In 4715 the plain m is r, but in no. 62 the tailed m is o ("protection", "Baron").

## Further readings in no. 62 using these values

(First session, 18 Sept. Superseded in part by the 22 Sept section below: b/6, φ/ɸ, Θ and the V2 guesses are corrected there.)

- **S1: "b 1 6 Ⱥ ÷ W 4 æ ⊡ − | ʃ" = "[b] de-pesche-ra [ʃ]"**, i.e. "…**depeschera** … dedans deux jours …". 1 is the code for de,
  6=p, W 4=ch. The first b is probably a code sign for the subject (the Pope?). ʃ is t in the key, or a code.
- **G: "Depuis que ⌘ Ƒ τ x̶ tt ◻ ∇ V 9 | ooo ⊡ Ⱥ" = "[⌘ Ƒ τ] mon maitre a esté retiré"**. The second line has the *dotted*
  square (r), so the tail is t-r-e; ∇=m. It is probably "Monseigneur le Cardinal mon maitre" (⌘, Ƒ, τ = code signs).
- S2 "Ƒ 3 tt h Ⱥ ◻" = "? d o ? e n". If Ƒ = "le" (as in G), this reads "le **doyen**" (h=y), which is a guess.
- C "φ tt o V æ ʃ ÷" = "vo? a ? t s". Possibly "vo[s] faits" (reading o as f, æ as i), but that is not supported by the key.
- I "W tt ◻ Ⱥ 9 ⊡ x̶ x̶" = "c o n e i r (+2 nulls?)". Not resolved.
- H "ʃ ɔ θ ɸ ɔ ◻ η − 7 6 ɸ 2". Not resolved.

## Open groups (original notes)

Transcription labels as in `solve.py`:

1. "Les jugemens de Dieu sont fort profons et inscrutables. **b 1 6 Θ ÷ | W 4 æ ⊡ − ʃ** dedans deux jours
   **Ƒ 3 tt ħ Θ ◻**." The first group is plausibly "…se sçaura" (÷ W 4 æ ⊡ − = s-ç-a-u-r-a), but 4=a and æ=u go against the table.
   Unread.
2. "Il ne vous fault rien dire pour ce qui touche **φ tt o v æ ʃ ÷**." Unread. It looks like "?o pa?ts" / "vos …".
3. "Depuis que **⌘ Ƒ τ æ Θ ◻ ∇ V 9 | ooo ◻ Θ** a esté retiré **ʃ ɔ Θ φ ɔ ◻ η − 7 6 φ 2** qui **W Θ ◻ Θ 9 ⊡ æ æ**
   plus particulierement que nul aultre." ⌘ is a decorated square, probably a title code ("Mr"/"Card.").
   The first group ends "…n ? a i t n e". Unread.

The glyph values in Tomokiyo's table are partial and some disagree with the cribs (his b=u, m=r, 8=c; the cribs give p, o, t).
So the table can't be applied blindly.

## Other sources tried

- **BnF fr. 4715 f. 2** (Gallica `btv1b52509819x`, canvas 17): Cardinal de Guise to Nevers, Soissons, 6 Oct 1586. Tomokiyo
  says it is in the same Nevers-Piles cipher, and it has an interlinear decipherment. It is a full page (~900 signs) in the
  same glyph family (W, ÷, ◻, 9, φ, æ, ooo, 3, 1, 7, ∇, η). The clear text is written *above* each cipher line: "Certes"
  sits over W c e ɔ o ✕, so W=c. But the interlinear is sparse and cursive, and not letter-aligned. Recovering the key from it
  would need a full transcription of the page (the sormano-style segment/cluster pipeline). That is the next step if this
  letter is to be finished.
- **fr. 3612** (Tomokiyo's source for the table): catalogue notice `cc50062c` has no Gallica link, so it is not digitised.
- Nevers-Pellevé and Nevers-Guise tables (`NeversPelleve.png`, `NeversGuise.png`): different glyph sets, no fit.
- `solve.py` anneals the unread signs under a 6-gram French LM, with each group scored in its clear-text context.
  The groups are too short: it only stabilises the signature ("baron").

## Session 22 Sept 2026: second pass with fr. 4715 f. 2 and Tomokiyo's table

Files: `no62_cipher.txt` (the 14 cipher runs as sign tokens, 91 signs, measured), `decode62.py` (key with the source of
every value, prints the reading and measures the fraction), `fr4715_f2_aligned.txt` (fr. 4715 f. 2 at full resolution:
all 29 cipher lines viewed, about 50 words aligned sign-by-sign with the interlinear; the rest not transcribed).

New values and what they give:

- `Ƒ` = **le**. In fr. 4715 the s-with-bar sign is "le" ("pour le bien", "le monde"). S2 `Ƒ 3 tt ħ θ ◻` = **le doien**
  (ħ = i, Tomokiyo's second i form).
- `⌘` = **Mr** (Tomokiyo's code list). `x` = **m** (fr. 4715 "madame", "qui monstrent"). `⋕` (H with two bars) = **o**.
  G = "Depuis que **Mr le [τ] mon maistre** a esté retiré". τ is still unread; "Cardinal" is the likely sense (M grade).
- H `ʃ ɔ θ φ ɔ ◻ η − 7 b ɸ q` = **j'ay veu ung advis**. ʃ = jay (fr. 4715 line 1: "ʃ receu" = "Jay receu"),
  ɔ◻η = "ung", b = v (Tomokiyo u/v), ɸ = i as in "protection".
- I `W ⋕ ◻ Ⱥ 9 ⊡ x æ` = **confirme** (Ⱥ = f, Tomokiyo's f). The passage reads: "Depuis que Mr le [τ] mon maistre a esté
  retiré, j'ay veu ung advis qui confirme plus particulierement que nul aultre" — the writer has seen a notice that
  confirms the news (Henri III's death) more precisely than any other. A constrained word search over the fr-gutenberg
  lexicon ranked "confirme" first among sense readings.
- Corrections: the S1 sign read as `Ⱥ` before is a θ (e); the sign after `x` in G is `⋕`, not tt; the signature's last
  sign is `Ħ` = n (fr. 4715 H = n), so **Baron** is read, not Barot.
- `a` = f and `n` = et (fr. 4715 "ferons", "responces et", "et a mon avis"). This makes V2 `n a æ η ◻ θ` = "et f e g n e",
  which is not sense; the "Champaigne"/"regne" guesses do not survive. V2 stays unread.
- C `φ tt o V æ ʃ° ÷` gives v-o-p-a-e-?-s with the known values: no sense ("vos amis", "vos gens" each need one value to
  break). Unread.
- fr. 3612 (Tomokiyo's source, six Piles letters with interlinear decipherments) was searched again on Gallica (SRU):
  not digitised.

Measured (`python decode62.py`): 91 cipher signs, **75 read as sense = 0.824** (before this session, the same count over
the readings then in NOTES gave 47/91 = 0.516).

## Session 5 Oct 2026: push toward 95%, image re-check and sense measure

- **Measure check.** The old `decode62.py` counted a group as read from a hand-set flag (`READ`); it did not test sense.
  It now also scores every group's reading (or, for unread groups, its letter-value decode) with `lang` model
  `fr-1600-letters` (per-char score; threshold -4.0: sense readings score -0.03 to -3.3, random strings about -11).
  The LM agrees with every hand flag: the 12 read groups pass, C (-6.8) and V2 (-4.5) fail. Fraction unchanged, **75/91 = 0.824**.
  (The script also crashed on the cp1252 console; fixed with a utf-8 stdout.)
- **Re-transcription at native resolution** (canvases 260/261, `img/c26x_full.jpg`, 2-4x crops):
  - V2: the fifth sign has an inner mark like V1's dotted ⊡ (Cassin's ◻ is clean) -> **⊡ = r**. V2 now decodes
    et-f-e-g-r-e. The ending "…gre" suggests "[à vostre] … gré", but n a æ give no sense ("et fe"); not counted.
  - C: the sixth sign is the small hooked ʃ that fr. 4715 uses for y/ay ("+ v ʃ" = l'ay), not the jay code; the last sign
    is the same ÷ as in V1 and Cassin; o = p (fr. 4715). C decodes v-o-p-a-e-y-s. "vos pays"/"vo[stre] païs" is close but
    needs a missing s and e->i; a context guess, not counted.
  - S1 Ƃ, S1 ʃ, G τ: viewed again; single code signs with no attested value anywhere available.
- Lexicon search (lang/corpora) on ??egre, ???gre, vo?pa??s, ?o?a??s: nothing that fits both values and context.
- Result: 95% is not reachable from the available material. Unread 16 signs = 3 code signs + C (7) + V2 (6); reaching
  95% would need C and V2 both read, which needs the missing values of n, a, æ (in V2) and the C homophones from
  fr. 3612 f. 9 (not digitised).

## Status

**Read in part, 82% measured.** The letter's substance is in clear; the cipher runs now read:
depeschera … dedans deux jours **le doien**; **la protection**; Mons. **Cassin**; **vostre** […];
**Mr le [τ] mon maistre**; **j'ay veu ung advis qui confirme**; signature **Baron**.

## Key replay (1 Dec 2026)

`replay.py` lets `python docs/_replay.py orbais` apply decode62.py's key (KEY, the per-group ꝥ = l, and its UNREAD
code signs; the same table as `texts/key.md`) to `no62_cipher.txt` and compare it with the cipher runs of
`texts/no62_reading.md`. The reading does not mark the runs in its text, so each run is taken from it by the clear words
around it (as its Notes list them), one run per passage (S1, S2, C, P, Cas, V, G, H, I, Sig); clear text is left out on
both sides, and the unread groups C and V2 are holes on both sides. All 75 valued signs give the reading's letters;
five are open codes or unread groups. Over the 17 words of the runs, 15 were the key's output and 2 differed with no
mark: *Cassin*, where the five signs give *casin*, and *Monsieur*, where the code sign ⌘ gives *Mr*. They are now
*Ca[s]sin* and *M[onsieu]r* in the reading, with a note under its Conventions; no letter changed. The replay now finds
every difference marked. Weakness: several values (6, 8, ɸ, ⋕, x) were set from this letter's own clear context (K in
decode62.py), so for those signs the check is circular.

## Remaining gaps

- S1 first sign `Ƃ` (subject of "depeschera": Sa Sainteté? il?) - blocker: no-key-material; a single code sign, no entry in Tomokiyo's table and not on the aligned part of fr. 4715 f. 2
- S1 last sign `ʃ` after "depeschera" - blocker: no-key-material; the jay value does not fit here, one sign
- G `τ` (after "Mr le") - blocker: no-key-material; one code sign, sense probably "Cardinal", no key entry
- C `φ tt o V æ ʃ° ÷` ("ce qui touche …") - blocker: no-key-material; known values give v-o-p-a-e-y-s (5 Oct: ʃ° = y), not sense; the missing values would come from fr. 3612 (not digitised)
- V2 `n a æ η ⊡ θ` ("à vostre …") - blocker: no-key-material; re-transcribed 5 Oct (⊡ not ◻), known values give et-f-e-g-r-e, not sense; same source missing

Closed (taken out of the open list, 23 Oct 2026): no. 62 as a running text: closed 23 Oct 2026 (texts/no62_reading.md)

## Escalation

- [x] retry (23 Oct 2026): clear text transcribed, runs set in context, C and V2 retried in full context; unread

- [x] siblings: fr. 4715 f. 2 (same cipher, interlinear) fetched at full resolution, 29 lines viewed, ~50 words aligned (`fr4715_f2_aligned.txt`); lines 7, 9-11, 13, 16, 18, 21-29 not aligned sign by sign
- [x] clear-pages: the letter itself is clear except the 14 runs; its context gave the cribs
- [x] known-keys: the three keys bound in fr. 3413 (nos. 53, 61, 69) tested, none fits; Tomokiyo's Nevers-Piles table used; Nevers-Pellevé and Nevers-Guise tables do not fit
- [x] print: no edition of no. 62 found; Tomokiyo's cryptiana nevers.htm is the only discussion
- [x] key-rebuild: key extended from fr. 4715 f. 2 and Tomokiyo; constrained word search (fr-gutenberg lexicon) over C, I, V2
- [x] retry (5 Oct 2026): C and V2 re-transcribed at native resolution, LM sense measure added; still unread
- [x] retry: every unread run (S1 ends, S2, C, G, H, I, V2) re-decoded with the extended key and regraded; S2, G, H and I now read. Still possible: a full sign-by-sign transcription of fr. 4715 f. 2 (lines 7, 9-11, 13, 16, 18, 21-29) might give τ, ʃ°, Ƃ or the n/a pair; fr. 3612 (not digitised) is the real key source

Images: `img/` (git-ignored). Full-resolution pages `btv1b52510705j_f259-261_full.jpg`, `btv1b52509819x_f17/18_full.jpg`,
line crops in `img/g4715/`.
