# Reading of figaro1884oct09 (Le Figaro, 1884-10-09, Catalogue #5914)

Three-line French *K. 4.* personal notice in *Le Figaro* (9 October 1884) encrypted with a structured alphanumeric substitution: Caesar +1 on consonants (`b->c`, `c->d`, `d->e`, `f->g`, `g->h`, `h->i`, `l->m`, `q->r`, `s->t`, `t->u`, `v->w`), reverse vowel digits (`2=u`, `3=o`, `4=i`, `5=e`, `6=a`), and frequent-consonant digits (`7=m`, `8=r`, `0=n`). The street number `10` (*10, boulevard des Invalides*) appears in cleartext.

# @L01: samedi a lheure que tu ecriras deva[n]t [le]
# @L02: du boulevard des invalides en voiture
# @L03: fermee ton georges

- Full French: *K. 4. — Samedi à l'heure que tu écriras devant le 10 du boulevard des Invalides en voiture fermée. Ton Georges.*
- Mechanical strings: `L01: samedialheurequetuecrirasdevantme` / `L02: duboulevarddesinvalidesenvoiture` / `L03: fermeetongeorges` (`n5` decodes mechanically to `me`, a compositor misread of `m5` = *le*; `e5w6ou` prints lowercase `o` for digit `0` = `n` in *devant*; `r 25` has an intrusive space inside *que*; `g587.55.` has an intrusive period inside *fermée*).
