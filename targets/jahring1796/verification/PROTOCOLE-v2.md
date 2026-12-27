# Protocole v2 (25/12/2026), écrit APRÈS l'ajustement v1 sur L01-L07 et AVANT toute mesure sur L08-L15
La v1 (PROTOCOLE.md, ajustement.txt, cle_gelee.tsv) est conservée telle quelle. Sa règle aurait retenu H3 : sans contrainte
d'unicité, la substitution « libre » envoie presque tout sur e, n, s, d ; son score monte (-2,089) mais le texte n'a pas de sens.
C'est un défaut du critère de choix. La correction ci-dessous a été décidée après avoir vu l'ajustement v1.
## Changements (scripts/ajuste_v2.py) ; tout le reste de la v1 est inchangé
1. H3 : les lettres chiffrées reçoivent des valeurs toutes différentes (substitution simple au sens propre) ; chiffres libres.
2. H1 : chiffres cherchés par paires et non un à un (la v1 s'est arrêtée sur 3=r, 5=e, optimum local).
3. H1b : même décalage sur un alphabet de 25 lettres sans j (i et j confondus, usage du temps) ; suggéré par « jch », « jn » en v1.
4. Règle : la meilleure de H1/H1b, sauf si H3 la dépasse de 0,15 ou plus.
Mesure unique : scripts/mesure_v2.py (identique à mesure.py, lit cle_gelee_v2.tsv), critères A et B inchangés.
À titre d'information, et après la mesure seulement, la clé v1 sera passée sur la même portion ; ce chiffre ne décide de rien.
