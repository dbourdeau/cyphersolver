# Phase 1 (30/12/2026) : une seule paire, 0568-014

- Couverture de 0566-005 par la table seule : 14 groupes sur 105 (10 sûrs, 4 probables).
- Mesure unique, critère `CRITERE.md` haché avant (`GEL-3-CRITERE.sha256`), sortie `MESURE.txt` : **les deux critères échouent**. M1 : 73/89 = 0,820 pour 0,85 (témoins : 0,045 au plus). M2 : 0,316 pour 0,50 (témoins : 0,126 au plus). Règle non validée.
- Règle candidate, trouvée en regardant cette table : public n, m = n-1, page p, colonne c, ligne u ; groupe = (p div 9)+1, (p mod 9)+1, « 0864297531 »[c], « 2468013579 »[u].
- Après coup : 13 des 16 écarts de M1 ne portent que sur le dernier chiffre, souvent sous l'encre ; 5839 (稟) et 4702 (馮) sont à la place publique des variantes 禀 et 溤.
- 平密 1930 (PR #4800) : 0 caractère commun compatible sur 19 lignes ; autre carnet.
- La règle est FIGÉE ici telle quelle pour la phase 2.
