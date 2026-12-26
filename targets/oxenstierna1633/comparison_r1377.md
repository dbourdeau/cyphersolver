# R0001377 Word-by-Word Comparison: Contemporary Decipherment (`contemporary_decipherment_r1377.txt`) vs Mechanical Decode (`decode_r1377.txt`)

Source: Stockholm, Riksarkivet, `SE/RA/1133/1133.08`, IIIF `R0001377_00325` (fol. 901), Axel Oxenstierna to Queen Kristina, Mainz, 6 December 1634.
Mechanical decode: `scripts/decode_r1374_r1377.py` -> `decode_r1377.txt` (**165/166 tokens = 99.4%**, **99/100 groups = 99.0%**).

| Line | Cipher groups | Mechanical decode (`R4126` + Rosetta) | Contemporary fol. 901 decipherment | Notes |
|---|---|---|---|---|
| L01 | `nn, 1745, 208^2, b, K, 997` | så god Also es hoos denne | *så gått man j denne* | `nn` = *så* (confirmed on 3200px scan, correcting earlier `in?`); `b` = *es* (`R4126` 4034) |
| L01 | `1, 3147, 27..81, 1753, 2138, 1593` | be-Schwer-ligkeit hafwa kundt skedde | *beswerligheet haffue kan* | `1` = *be-*, `3147` = *Schwer* + spelled *ligkeit* |
| L02 | `[E/3?], §, 2406, d.9, π, 22..26` | [au/aber] the medell till thes fournerende | *men medlen till des fournerende* | `[E/3?]` matches `β` (`R4126` 4011 *aber* = *men*) |
| L02–03 | `ll, a, 998, 803, nn, 44, 7[8], 72..25` | sijn durch desse confusion så k[n]appe vordne | *äre genom denne Confusion så knappe wordne* | `ll` = *äre* (as in R4338); final `8` of `78` (`n`) clipped at right paper edge |
| L03–04 | `6, o, ee, 3832, 44..53, a.6, cc, aa, 955, 2186, 17..25, θ, 1762` | Der daß intet wäl kan sii som ther med där länge skall kunne uth-hålla | *att wij icke wäl kan sij huru man dem utj längden skole kunne uthålla* | Every content word matches |
| L04–05 | `2004, 3370, 955, 1328, 919, ll, cc, d.9, 26..81, 3185, 3770, rr, 69..53` | interim göra där fienden att sijn ther till elargieret sigh myckit och brei[t] | *Interim gör fienden sigh tilert [elargieret] och spargirer sigh widt och bredt* | Chancery paraphrased `elargieret` as *tilert och spargirer* |
| L06 | `η, 198, 2629, rr, 74..83, b.7, qq, qq, 73..83, d.9, 12?` | på all orter och auanciret emot oss oss angdt till [z] | *på alle orter, och avancerar emot oss, att hålla sigh ängdt* | `d.9, 12?` underlined at line end; chancery expands *att hålla sigh ängdt* |
| L07 | `§, 2406, e, 10, 3623, 1, 2508, rr, 3503` | the medell für zum underhalt be-nemen och förhindra | *medlen till underholdet att förtaga och förhindra* | **Key correction:** `2508` in `DECODE R4126` p.11 col.4 reads *nemen* (= *nehmen*, not *nennen*), so `1 + 2508` = *benehmen* = ***förtaga*** |
| L07 | `qq, 198, 3296, rr, 807, aa, tt, 232^n, 307^n, 307` | oss all succurs och conjunction med wår andre armeen | *och aler succurs och conjunction med andre wår armeer* | Exact match |
| L08 | `3300, c, 3955, 198, ll, 2294, cc, aa, qq, 57..19, d.9, 1762, rr, ll, 967, ŧ, 3783 1/2` | Summa han drager all sijn macht ther med oss varm till hålla och sijn dessein i wärket | *In Summa, han drager all sin magt tilhopa at hålla oss warma, och sin desseing i wärket ställa richtigt* | Exact match |
