# Décisions fixées AVANT de voir la validation croisée de la table v4 — 09/12/2026 (fil 🔓, Claude Opus, sous-agent)
- Table v4 = même méthode que v3 (scripts-v3 inchangés sauf la liste des unités, passée par variable d'environnement) :
  départ table v2 (prior) + alignement indépendant de zéro, 12 itérations, bande 250 ; statut déclassé si divergence.
- Apprentissage : A, B (corrigé), J29, U248, U500, U510a, U518, U523, N17 (désormais apprentissage, sans bouche-trous),
  U086, U096, U300, U308, U363, U427. Tenue à l'écart : U341 (CHOIX-TENUE-313e.md), jamais dans aucun calcul.
- Préparation des clairs : préfixes de ligne `L01 ` retirés mécaniquement (`sed -E 's/^L[0-9]+ //'`) pour TOUS les clairs
  (en v3, CLAIR-U248 et CLAIR-U500 gardaient ces préfixes : un « l » parasite par ligne, défaut corrigé ici).
- Table mesurée = statut `sûr` seul (règle de 313d, non rediscutée) ; aucune autre sous-table ne sera essayée.
- Validation croisée « une dépêche de côté » : rapportée telle quelle. Fable API seulement si la CV (sûr seul) a au moins
  un bloc concluant sous 0,85 ou une médiane < 0,88 ; dans ce cas un seul run ≤ 6 USD, sans U341.
