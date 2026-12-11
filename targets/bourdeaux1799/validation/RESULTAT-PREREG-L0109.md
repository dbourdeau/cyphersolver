# RÉSULTAT PREREG v2 — L0109 (N° 11, Berlyn 17 Augustus 1799) — mesure unique, 04/12/2026 ~20:05 UTC

PREREG : PREREG-L0109.md (sha256 1006de71…, freetsa 19:28:48 GMT). Table : TABLE-entrainement-v2.tsv
(sha256 8b43b630…, 193 entrées : 161 H + 32 M2 ; script table_v2.py 279201d3… ; sources N01 N02 N04 N07 T0113
T0118 T0122 T0135 ; jamais L0109 ni N09). Chiffre : transcriptions/L0109-chiffre.txt (fusion A/B 0109R+0110L+0111R,
275 groupes, gelé GELS-lot3.sha256). Clair : clairs/L0109-clair.txt (0110R, corps 186 mots / 1124 car., gelé
GEL-L0109-clair.sha256, transcrit APRÈS le gel de la table, sans accès à celle-ci).

Commande : outil.py mesure TABLE-entrainement-v2.tsv transcriptions/L0109-chiffre.txt clairs/L0109-clair.txt 1799 200
Sortie : score=0.6984 decodes=63 groupes=273 ctrl_max=0.3016 ctrl_moy=0.2333 ecart=0.3968

Verdict : **ÉCHEC** (score 0,698 < 0,85 ; écart +0,397 ≥ 0,30 et 63 ≥ 40 décodés satisfaits). Non refait, non assoupli.
Lecture : signal net du même code (44/63 décodés en ordre avec le clair contre ≤ 19 pour les contrôles), mais une
table « mots entiers » sur un nomenclateur largement syllabique (≈ 1,3-1,5 groupe/mot) ne décode que 23 % des groupes
et garde ≈ 30 % de valeurs fausses. Conséquence (PREREG) : la lecture de 0224R n'est PAS validée.
Écart déclaré : fusion.py v2 (lot 3) garde le `?` quand A et B doutent tous deux ; 0224R v2 = derniers groupes de
L01-L07 relus sur bandes/v2 (bandes v1 coupées à droite) — sans effet sur L0109 (lignes complètes, vérifié sur scan).
