# Supplement of 25 December 2026 to `targets/beuningen1653`

This supplement adds thirteen previously unread 1653–1654 cipher letters (`133` of `156` bare cipher words read strictly from the key, `85.3%`; `117` strictly new against all printed editions — including Nanningh Keyser's 25 January 1653 Copenhagen dispatch in the same 1–66 key) plus direct manuscript glosses confirming every "proposed" value in the parent table (`4, 5, 8, 20, 21, 32, 46, 55, 57, 58, 60`, plus `190`, `285`, `289`), without modifying any existing file by Chen-Yu Chu, Andrew Beling, Brice Dudout, or warrofua.

Craig Vander Galien checked eleven disputed signs by eye, blind, with four hidden control signs. The rest of the figures and readings were checked only by AI models (internal).

AI disclosure. Google Gemini models found, transcribed and read these passages and reviewed the result; Anthropic Claude organised the work and checked single signs. All model reviews were internal. Craig Vander Galien is responsible for the submission.

## Key additions (`key_1653_1654.tsv`)

Direct contemporary interlinear glosses from `3.01.17 inv. 2010–2012`, `inv. 1832:0027R–0030L` (Boreel), `inv. 1530:0011R–0019R` (Keyser), and `inv. 2:0077R` (De Witt) confirm every letter value previously marked "proposed" or missing in the parent `key.tsv` (and independently verify R. Fruin, *Brieven van Johan de Witt* I, 1906, p. 72). Five values (`46, 58, 60, 289, 190`) were added from contemporary glosses after the bare `inv. 2` passages were seen (`46, 58, 60` were already in Fruin 1906 p. 72; `289` has 5 gloss witnesses; `190` rests on 1 single direct gloss on `1530:0019R`):
- `4=a` (`1832:0028L`, `1530:0015R`, `1530:0019R`), `5=a` (`2010:0011R`, `1832:0028L`), `8=a` (`2010:0013R`, `1832:0028L`), `20=f` (`2011:0037R`, `1832:0028L`), `21=f` (`1832:0028L`), `32=k` (`1832:0028L`, `1530:0012L`), `46=q` (`1530:0019R`), `55=u` (`2010:0009R`, `2010:0011R`), `57=v` (`2010:0039R`, `2011:0037R`, `1832:0028L`), `58=u` (`1530:0015R`), `60=w` (`1832:0027R`).
- New direct-gloss nomenclator codes: `285 = Ambassadeur` (4× across Van Beuningen `2010:0011R` and Boreel `1832:0030L`), `289 = Resident / minister` (5× across De Witt `2:0077R` and Keyser `1530:0012L, 0015R`), `190 = de Coninck van Spagnien` (1× single direct gloss on Keyser `1530:0019R`). Note: paragraph 2 of Keyser `1531:0019R` / `8464:0200R` also confirms Denmark-theater codes `131 = vlote van Denemarcken`, `133 = de Sont`, and `137 = de Sweetse vloote`; `133 = de Sont` is intentionally kept out of `key_1653_1654.tsv` because it is singular and does not fit plural `133:` (*kunnen*) in Van Beuningen's Sweden-theater letter `1654-03-20`.

## Thirteen new letters

| Document | Shelfmark | Bare words read / all | Strictly new | State |
|---|---|---:|---:|---|
| `1653-01-25` (Nanningh Keyser) | `3.01.17 inv. 1531:0019R; 1.01.02 inv. 8464:0200R` | 2/2 (100.0%) | 2 | read |
| `1653-03-17b` | `inv. 2:0081R` | 7/7 (100.0%) | 7 | read |
| `1653-08-19` | `inv. 2:0358L` | 3/3 (100.0%) | 3 | read |
| `1653-11-18` | `inv. 2:0656R` | 8/8 (100.0%) | 3 | read |
| `1654-03-20` | `inv. 2012:0025L` | 12/13 (92.3%) | 12 | read in part |
| `1653-04-14` | `inv. 2:0117R, inv. 2:0118L` | 24/28 (85.7%) | 24 | read in part |
| `1653-04-07` | `inv. 2:0106R, inv. 2:0107L, inv. 2:0107R` | 27/32 (84.4%) | 25 | read in part |
| `1653-03-17a` | `inv. 2:0076R, inv. 2:0077L, inv. 2:0077R` | 12/12 (100.0%) | 3 | read |
| `1653-03-31` | `inv. 2:0094R, inv. 2:0095R` | 5/6 (83.3%) | 5 | read in part |
| `1653-02-16` | `inv. 2:0054R` | 4/5 (80.0%) | 4 | read in part |
| `1653-09-02` | `inv. 2:0392R, inv. 2:0395R` | 13/17 (76.5%) | 13 | read in part |
| `1653-03-24` | `inv. 2:0085L, inv. 2:0085R, inv. 2:0088R, inv. 2:0089L` | 4/6 (66.7%) | 4 | read in part |
| `1653-07-22` | `inv. 2:0282R, inv. 2:0284L` | 12/17 (70.6%) | 12 | read in part |

Two additional dotted letters audited in `dewitt1653_dots` (`v5_10` 7 Nov 1653 and `v5_12` 9 Dec 1653) yielded 0 new words against *Secrete Resolutien* I p. 117 / Fruin & Japikse I p. 110 n. 2 and are omitted here. On `1653-07-22`, Spain's offer to Parliament (`w14–w17`: `190, 162, 114, brecken`) appears in substance in Aitzema Vol. 3 p. 857 and *Verbael* p. 83 (though Scheurleer p. 174 prints dots and substituted *handelen*), whereas Cromwell's crown or perpetual dictatorship (`w01–w13`) is absent from all printed editions checked.
