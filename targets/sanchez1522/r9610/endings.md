# Adorno's plan and the verb at the Alpine pass

## The ending pil

Two positions in [the June cipher](../dudout/R9614_signs.txt) align
with [the contemporary court copy](../R9613_decifrado_f206.txt).

| R9614 | Groups | Court copy |
| --- | --- | --- |
| 208v.13 | P m t4 3 n pil Yo | 29 *uno de los fundamentos* |
| 208v.28 | P m & 3 n pil | 39 *con todo fundamento* |

With m as u, the first five positions spell *funda*. The clerk gives
**mento** both times, with the plural carried separately by Yo.
The existing key's *mente?* gives *fundamentes* and *fundamente*.
Compare [R9653 299v.6](../R9653_cipher.txt), where *fundamento* is
spelled with m, en, t and o after *funda*, without pil.

In [October](../dudout/R9640_signs.txt) the break at 140r.26–27 cuts
a word in two. Join `tt 4 t4` to `Lo n pil` before the clear words
*de geronimo adorno*. With tt as p and Lo as s this reads *el
pensamento de Geronimo Adorno*, Adorno's plan. Lo as s is an extra
assumption here. The mechanical decoder gives t. The earlier editor
had already allowed Lo as s in other places. Compare
[CSP Spain II, no. 491, pp. 496–497](https://www.british-history.ac.uk/cal-state-papers/spain/vol2/pp484-502#mt1-13).
Sánchez tells Centurio he considers Adorno's plan wise. As outlined
[in the October comparison](titles.md), the calendar describes a
related text with a different date and folios. It supports the sense
but cannot supply the original spelling.

The same value produces *acatamento* in both passes of 134r.12 and
*con sentimento* at 65v.16, where the first syllable belongs with
*sentimento* in modern word division. The trial preserves the split.
An expansion to *-miento* is plausible outside the court alignment.
In March 27r.28 *buen [fag] [pil]* would give *buen tratamento* if
fag = trata. A second instance at 65v.26 gives *tan mansos y
tratabres* with Lo as s. The proposed *tratables* additionally
requires l in place of the r from g. Keep the March noun tentative.

A check of printed forms gave a warning about missing i. In the
Somoza text layers *buen tratamento* occurs at PDF pages IV 468,
V 268 and V 292. The scans show faint or broken type at the expected
i in *tratamiento*. The same problem affects *consentimento* at
X 691. At [X 362](https://www.enriquebolanos.org/media/publicacion/coleccionsomoza_tomo10.pdf#page=362)
the print itself gives *fundamiento*. None fixes Sánchez's spelling.

## The proposed stem lif

The October editor of [R9593](../R9593_reread_log.md) suggested
*proveer* from March 27r.12. Taking lif as **prove** makes the
following ꝗ supply the final r. The envoy had gone *a [?proveer] lo
y obviar el passe*. The [May transcription](../dudout/R9607_signs.txt)
lets us test that proposal against several endings.

| May | Groups | Trial |
| --- | --- | --- |
| 65r.10, 65v.19, 66r.10 | lif g | proveer |
| 65v.22 | lif g vuc | proveydo |
| 65v.24 | lif g ai n | proveeria |
| 66r.20 twice | lif Z t4 and lif g n & | provean and proveeran |

The g of *proveydo* uses the y alternative already allowed by the
transcription. The other four g endings use r. In March 27r.28
`lif g ꝗ ϙ h &` instead gives *proveyrlen* with g as y or *proverrlen*
with g as r. Neither yields a clean continuation. Keep this gap and
dug open. The five later dispatches were used to test the fit of the
stem in context. No additional court decipherment establishes it.

## Reproduction

Run `python -B r9610/endings.py` in targets/sanchez1522 to verify the
[comparison](ending_hits.tsv). Pass an output directory to retain
the temporary keys and all five complete trials. The script compares
every decoded line to the [title trial](titles.md), changing pil
and lif only in the test key. The edited column marks proposals with
braces and additional letter problems with daggers. It includes the
separate fag suggestion and the line preceding the October join.
Only the March Spanish and English readings have been edited in place.
No new sure-word count or change to the shared key is claimed.
