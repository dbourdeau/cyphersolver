# Key provenance, Swedish diacritic extension, and status

## 1. Published base key (Brice Dudout, System A / *Chiffer n:o 1*)

All frozen-key tests and diplomatic literal decodes in this edition use **Brice Dudout's published System A French keys without modification**:

- [`key_c02.json`](key_c02.json) (`sha256: 1813621c87e836f3b20610b544239e892726b419ea5a02fc9ff71fa768b87285`) — primary frozen key, verbatim from `dbourdeau/cyphersolver` commit `5ce87c119813ab5c8b9beecd3783d1792a9be8b0` (`targets/duben1764/sysA_1616/keyc02/key_c02.json`).
- [`key_c01.json`](key_c01.json) (`sha256: 3fcecea8afc3f0e8649c1d38ccca799bcd3ca1a5155552db0fb7b972da8fb0eb`) — earlier smaller key trained solely on the French letter starting on K 259 image `96`, verbatim from `targets/duben1764/dudout/system_a/key_c01.json`.

Both files are reproduced under the MIT License ([`UPSTREAM_LICENSE.txt`](UPSTREAM_LICENSE.txt)). On the full second-pass transcription (`documents/87-89_v2.txt`, 1,204 inline base slots: 49 `<100` nulls, 5 `100` nulls, 1,150 non-null groups `≥101`), Dudout's unmodified `key_c02.json` directly maps **974 / 1,150 (84.70%)** of non-null groups (**245 / 289 = 84.78%** in the unwitnessed continuation `88R12–89R05`).

**Cross-language confirmation of `355 = ig` (`vetted`):** In Dudout's French reading of `90R–93L`, `355 = ig` in `91L10` (`618 436 355 454 374` = *témoignoit*) was marked probable because of conflicting French alignments elsewhere. In `87–89`, `355` occurs **once** (`87R05` slot 19: `257 355 331 609` = *en-ig-he-t*, matching *Enighet* on `86L.08`; pass-1's faint `355` at `89R01` slot 14 is actually `328` = *h-* in *hvaraf*), giving an independent Swedish confirmation.

---

## 2. Our Swedish-diacritic extension and Swedish-attested additions

The cipher table was designed for French correspondence. Our full-resolution collation of `87–89` shows that the Swedish encipherer reused the exact same numeric table and adapted it to Swedish in two ways, documented in [`swedish_diacritics_and_additions.tsv`](swedish_diacritics_and_additions.tsv):

### A. Handwritten Swedish diacritics over base numerals (`vetted` mechanism)

Ninety-two base groups across `87–89` carry a supralinear Swedish diacritic directly over the digits:

- **Ring mark `°` (U+00B0, 20 occurrences):** written over *a*-groups to represent **å** (e.g. `499°` = *på*, `554°` = *rå-*, `451°` = *nå-*, `132°` = *åt-*, `214°` = *då*, `278°` = *få-*, `294°` = *frå-*, `330°` = *hå-*, `399°` = *lå-*, `581°` = *så*). At two slots (`88L07` `581°` in *säga*, `88R14` `292°` in *inför*) the scribe wrote a ring `°` where Swedish orthography expects `¨`; `87L01` `429°` is unattested in the clear.
- **Diaeresis `¨` (U+00A8, 72 occurrences):** two dots or short ticks written over *a*-groups for **ä** and *o*-groups for **ö** (e.g. `581¨` = *sä-*, `664¨` = *vä-*, `130¨` = *är*, `115¨` = *äg-*, `214¨` = *dä-*, `330¨` = *hä-*, `421¨` = *mä-*, `601¨` = *stä-*, `123¨` = *än-*, `145¨` = *bä-*, `304¨` = *gä-*, `627¨` = *trä-*; and `292¨` = *för*, `585¨` = *sö-*, `150¨` = *bö-*, `220¨` = *dö-*, `281¨` = *fö-*, `436¨` = *mö-*, `454¨` = *nö-*, `475¨` = *ö-*, `481¨` = *ö-*, `490¨` = *ör-*, `604¨` = *stö-*).

All frozen-key statistical tests strip these diacritics (and fold Swedish `å/ä/ö` to `a/o` via NFKD normalization) so that Dudout's published French keys are tested strictly unmodified.

### B. Swedish-witnessed codes and continuation-only codes (`candidate` / `lead`)

None of these additions are injected into `key_c02.json` or used in the frozen-key statistical tests. They are documented strictly for reading the continuous Swedish text and clearly ranked by standing in [`swedish_diacritics_and_additions.tsv`](swedish_diacritics_and_additions.tsv):

1. **Overlap-witnessed Swedish values (`candidate` — attested directly against clear `85–86` across `87L01–88R12`):** includes both unmapped System A slots (`145=ba/bä`, `150=bo/bö`, `203=cr`, `227=edit`, `234=dri`, `277=ff`, `303=g`, `306=gi/g`, `311=gen`, `328/329=h`, `332=hi`, `333=ho`, `378/379=k`, `380=ka`, `398=l`, `457=nes`, `462=nom`, `475/481=o/ö`, `487=om`, `490=or`, `562=re/ren`, `604=sto/stö`, `605=Stockholm`, `720=1`, `721=2`, `722=3`) and Swedish-specific readings where Dudout's French key carries a French-only or contested value (`112=af` vs `c02` `s`; `252=ej` vs `c02` `eil`; `478+328/329/378=och` vs `c02` `478=equioc`; `492=os` vs `c02` `ne`; `600=st` vs `c02` `stru`; `16=null` vs `c02` `mo`).
2. **Continuation-only values (`lead` — attested only in unwitnessed `88R12–89R05`, not independently validated against a clear):** `308=gu` (2× in *Gud*), `459=nes` (2× in *synes*, parallel to `457=nes`), `152=ber` (1× in *Stackelberg*), `570=s` (1× in *svarade*), `108=ab` (1× in `Aborfors[?]`, alphabetical between `107=a` and `109=ac`, vs `c02` `a`), `724=5?` (1× in `den [724=5?] januarii`, linear continuation of `720=1, 721=2, 722=3`), and open hapax legomena `111` (`89L09`) and `565` (`89L10`).

*Note on the earlier exploratory 4-code fit:* Pass 1 tested an exploratory 4-code Swedish addition (`252=ej`, `303=g`, `306=gi`, `380=ka`) trained on canvas `87`. All four remain excluded from the frozen-key tests here and are tracked at `candidate`/`lead` standing in the supplement table.
