#!/bin/bash
# How the pilot's boxes were made (1 Jan 2027). Images are git-ignored; M = main checkout.
# BnF tiles: openapi.bnf.fr IIIF, 1500 px squares at full size, one every 5-7 s, joined with stitch_iiif.py.
#   fr. 15572 f. 43r = btv1b9061879d f47 · esp. 318 f. 122r = btv1b52503046q f458 · Baluze 155 f. 79r = btv1b9001401d f163
M=/c/Users/dbour/cypher; P=$M/research/ctts/projects; G=$P/_gallica; cd "$(dirname "$0")/.."
S="python segment_dense.py"; K="--scale 1 --keep-dots"
$S $G/sl47.png  $P/pilot_saintluc --crop .04 .005 .96 .30 --prefix f43 $K --ink 50 --xh 50 --cut 2.2
$S $G/es458.png $P/pilot_esp318 --crop 0 .13 .935 .42 --prefix f122 $K --ink 45 --xh 45 --cut 1.8
$S $G/ba163.png $P/pilot_sabran --crop .05 .102 .92 .665 --prefix f79 $K --ink 40 --xh 45 --cut 2
$S $M/targets/mercoeur1587/img/IMG_R4158_I24487_P2.jpg $P/pilot_mercoeur --prefix p2 $K --ink 32 --xh 32 --cut 2.2
$S $M/targets/visconti1529/img/fr3045_f28_v54.jpg $P/pilot_visconti --crop .13 .225 .88 .74 --prefix f28 $K --ink 40 --xh 45 --cut 1.45
python pilot_2027-01/trim.py $P      # keep bands 01-04 (lines 1-12)
