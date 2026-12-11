# Forschungsbibliothek Gotha: three ciphered items (catalogue 1160 and two new leads), 4 Dec 2026

Brice Dudout (with Claude). Text only: there are no images, crops or thumbnails in this folder.

Credit for A and B: Forschungsbibliothek Gotha der Universität Erfurt; photographs D. Gehrt. The library sent study photographs. We do not reproduce them, so the shelfmarks and folios below are the way to look. Item D is on free images; see its section.

AI agents (Claude, claude-opus-5-5) made the readings. Brice Dudout then did a blind review of the doubtful signs. He chose sign shapes without seeing the readings, and control questions were mixed in. The working files are in French, as frozen; this README gives their content in English.

Prior art checked on `origin/main` 6564001120 (4 Dec 2026): catalogue.json, research/leads.json, archive_requests.json, unsolved.htm, targets/, issues and PRs. Only A is known (catalogue 1160 / ar-750). We found nothing on B or D.

## A. Chart. A 40, Albrecht Kraus 1567 (catalogue 1160, ar-750): key found, partly glossed

**What it is.** The "Geheimsprache" is not a code vocabulary. It is a reciprocal letter substitution, and f. 186a gives the whole table: a clear alphabet with the secret alphabet under it, signed "Albrecht Kraus[sen]". Our transcription is below and in `A_chartA40_cat1160/measure/K186a.tsv`.

```
clear : a b c d e f g h i k l m n o p q r s t u v w x z
secret: m k z s i h l f e b g a t r u q o d n p p w x c
```

So the pairs are a↔m, b↔k, c↔z, d↔s, e↔i, f↔h, g↔l, n↔t, o↔r and p↔u(v). The letters q, w and x stay the same.

**The letters.** Ff. 187r-200v hold a memorandum and two letters to Duke Johann Wilhelm of Saxony, all in clear German. They concern the dispute of the Jena theologians (Flacius, Strigel, the Victorinus declaration). The dates are written in clear: "Jhena, dinstags nach Trinitatis 1567", which is 27 May 1567 and agrees with Kalliope, and "freitags nach Laurentii 1567". They are signed "Albertus Kra[us] Prothonotarius".

Only about 125-135 single words are enciphered, mostly names and titles. Some examples:

| Cipher | Clear |
|---|---|
| Vorhiddro | Professor |
| Welmtspa / Welmtspd | Wigandum / Wigandus (Johann Wigand) |
| pronomlit | vortragen |
| cp | zu |
| Dnrddigt (both passes read Durddigt) | Stössel(n) (Johann Stössel) |

There is no cipher on ff. 201r-202v. Our photographs end at f. 202v.

**Prior decipherment on the document.** About 55 words already carry glosses. Some are in modern pencil (ff. 187r-193v) and some in brown ink (ff. 189v, 200r-v). They include Magister, Doctor, Professor, Philosophiae, Ireneus, Flacius, Stössel, Wigandus, Chytraeus, Rostock and vniuersitet. The key is therefore ours to transcribe, not ours to find, and part of the text was read long ago. Your vetting of 3 Nov found no published reading, and we found none either.

**The pre-registered test failed.** See `A_chartA40_cat1160/PREREG-A.md`, time-stamped by freetsa on 4 Dec 2026 at 11:11:00 UTC (`.tsq`/`.tsr`).

- The test units were the words that both blind passes transcribed alike and that carry a readable old gloss. There were 11 of them.
- The result was **0.545, against a best of 0.000 for 200 shuffled keys**. That is a **FAIL** on the 0.85 bar.
- The first cause is a bug in our script. The way it built the inverse table left the secret letter v without a value, so Vorhiddro came out as "?rofesor".
- The second cause is that the two passes shared the same misreadings: r for e (ret for iet = ein) and u for n (Durddigt for Dnrddigt = Stössel).
- `measure_corrige_v.py` is a copy with the v bug fixed. It is a diagnostic only, it does not count, and it also gives 0.545. The remaining failures are the misreadings.
- No new measure is claimed. Every glossed word has now been seen, so no held-out portion is left.

**Corrections after the test.** These come from Brice Dudout's blind review of nine questions, set out in `A_chartA40_cat1160/RESULTAT-PLANCHE-A-0412.md`. He answered both control questions correctly (2/2). The seven target questions settled the following:

- u→n in Durddigt (Stössel), Hnzpgumned (Facultatis) and ufirgrlit (theologen);
- r→e in ret, giving iet = ein;
- three readings confirmed: roitipa (Irenaeum), vfegrde (Philosophiae) and sign 6 of ufirgrlit.

These corrections fix the transcription. They do not turn the failed test into a pass.

**Proposed status for 1160: "key found, partly glossed".** It is not solved. The work left is to settle the ~130 words one by one against the key and the glosses, and then to give a full reading of the enciphered words in context. The catalogue's "possibly a code vocabulary" can now be answered: it is a letter cipher.

## B. Chart. A 142 f. 219r-v, J. G. Lyßmann to J. E. Gerhard, 9 Feb 1649 (new lead)

**What it is.** This is a Latin letter in clear, written at Rätzlingen ("ex Museo") and dated 9 February 1649. It contains about 290 words of German in a simple letter substitution, using Latin letters, with words separated and capitals kept. The letter itself says that Gerhard had sent the key and that it was burnt after use: "Arcanum scribendi modum intellexi, clavem Vulcano tradidi".

**Key.** This is K1 in `B_chartA142_lyssmann1649/measure/K1.tsv`, cipher → clear. It was learnt only from the learning portion (f. 219r, points 1-4):

```
a=h b=t c=i d=k f=l / m(ſ) g=a i=e j=E k=n l=d m=o o=b q=r r=s s=t t=c/f u=u w=w z=z ß=t(t) &=v
```

Brice's review confirmed q = r seven times. Three values were read only after the test and are not validated: h = M, n = p and y = g. Brice sees the y form as the same sign as g, so y = g is doubtful.

**Subject.** The German passages are a confidential report on the daughters of a "Doctor Walter", with a view to marriage. They cover the daughters' ages, dowry ("Brautschatz"), piety and household skills, plus the remark "sapienti sat". The verso says that Walter had to dispute with the Calvinists at **Marburg** and would rather stay at a university. The pre-test reading had "Augsburg" here; Brice's review of the g/q signs gives Marburg.

Our working guess is that Walter = Michael Walther. We have **not** checked it.

**The pre-registered test failed.** See `B_chartA142_lyssmann1649/PREREG-B.md`, time-stamped by freetsa on 4 Dec 2026 at 10:52:19 UTC.

- The transcription came from two blind passes. They were settled on shape alone, following `REGLE-ARBITRAGE.md`, which was written before the passes. There were 74 arbitrations, listed in `RECONCILE.tsv`.
- The control portion was 204 tokens. The result was **0.779, against a best of 0.348 for 200 shuffled keys** (mean 0.147).
- It fails the 0.85 bar, although it clears the +0.30 margin.
- The causes were signs that never occur in the learning portion (h, n, y), the names (Magister, Walter, Calvinisten, Universiteten) and the passes' confusions between g and q and between f and ſ.
- The German lexicon used for the test (677,063 forms, 8.5 MB) is left out of this folder. Its source and sha256 are in PREREG-B.md, and `mklex.py` rebuilds it.

**Reading.** We read about 78 % of the words as sure, which is **below the 95 % bar**, so at best this is "read in part". The text is in `B_chartA142_lyssmann1649/reading_post_hoc.md`. It was made with the key in view, after the test.

Brice's review got 2 of its 3 control questions right. It missed the one on crossed f against long ſ. So the two readings that depend on that distinction ({mir} and {meiner}) stay probable.

`candidates.json` has one row for this letter.

## D. Chart. A 380 ff. 1-4, Johann Friedrich of Saxony to Gregor Brück, Ghent, 20 July 1549 (pointer only)

This is a German letter in clear. On f. 2r (view 3) there are about 6 cipher groups mixing figures and letters. They were deciphered at the time: there is an interlinear "gefehr" and a marginal note "den Bischoff von Arras und ander[e]", that is, Granvelle.

The images are free. The letter is in the Digitale Historische Bibliothek, https://dhb.thulb.uni-jena.de/receive/ufb_cbu_00030642, under a Public Domain Mark 1.0 that we checked in the record.

- The cipher is far too short for the 95 % rule on 300 characters, and the online resolution (about 880 px wide) is not enough to transcribe it.
- No reading or measure was made.
- We have **not** checked Mentz's edition of the correspondence (*Johann Friedrich der Großmütige*, 1903-08).

`candidates.json` has one row, marked EXISTING.

## Not included

Chart. A 407 (Neuser, about 1570) is held back until we have checked prior art (Mulsow 2014).

## Files

- `REGLE-ARBITRAGE.md`: the arbitration rule (sha256 91a349f1…), written before the blind passes.
- `A_chartA40_cat1160/`: PREREG-A (+ .sha256, .tsq, .tsr), RESULTAT-MESURE-A.txt, measure/ (frozen key, passes, script, and the diagnostic copy with the v bug fixed), blind/ (the two blind passes with glosses), RESULTAT-PLANCHE-A-0412.md (the review answers).
- `B_chartA142_lyssmann1649/`: PREREG-B (+ .sha256, .tsq, .tsr), RESULTAT-MESURE-B.txt, K1-paires-apprentissage.tsv and K1-evidence.txt (how K1 was learnt), RECONCILE.tsv, T-arbitree.tsv (the settled transcription), T1-passe1-brut.txt (the exploratory pass declared in PREREG-B), blind/, measure/, RESULTAT-PLANCHE-B-0412.md, reading_post_hoc.md.
- `candidates.json`: B and D.

## Maintainer review (round 7, 4 Dec 2026)

Checked by an AI agent for Daniel Bourdeau, not by a person, on the files of this folder: the sha256 of `PREREG-A.md`, `PREREG-B.md` and `REGLE-ARBITRAGE.md` match their `.sha256` files and the values above; `measure.py` for B reruns to 0.779 against a best of 0.348 (FAIL, as filed); the table of A gives Professor, Wigandum, vortragen, zu and Stössel from the cipher words listed (v and u share one secret letter). Not rechecked: the transcriptions (no image is committed), the 78 % figure for B, the prior-art search on D (Mentz not checked). The `.tsq` and `.tsr` files are the freetsa time-stamp request and answer of the two pre-registrations (a few KB each). `candidates.json` rows are leads only: B and D are not in `research/leads.json` or `catalogue.json` yet, and catalogue 1160 is unchanged (the proposed status "key found, partly glossed" is for the maintainer to apply).
