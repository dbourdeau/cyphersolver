# Protocole — AGS EST,LEG,1416,218 et 220 (Sfondrato à Philippe II, 13/8 et 27/11/1582)
Écrit le 24/12/2026 avant les copies complètes et avant tout calcul par programme.

**Déjà vu, donc exclu de toute mesure** : 218 ligne 1 et 220 ligne 1 (début du chiffre), lues à l'œil avec la clé pour reconnaître
le système. Les pages entières ont été vues à petite échelle. L'auteur de la copie A connaît les deux clés ; la copie B est
faite par un lecteur (modèle) qui ne reçoit ni clé, ni nom, ni but.

1. **Clés**, figées par SHA-256 avant décodage, rien n'y est ajouté depuis 218 ou 220 :
   - 218 : clé de l'ambassade de Gênes 1577 (K_P2 / idiaquez1577 `donjuan/key_frozen.json`, plus le trait `|` = u de K_P2 et les règles
     déjà publiées : tréma = consonne double, soulignement r -> l), plus les codes de notre K3 (doria-1572, 28/10/2026).
   - 220 : `sfondrati1583/key.tsv` + addendum du 1/12/2026 (tttzqw ; addendum Dudout), décodeur `decrypt.py` du dépôt, inchangé.
2. **Copies** A et B selon SIGNES.md ; comparées signe à signe ; chaque désaccord tranché **sur la forme**, image à l'appui, avant décodage.
   Copie arrêtée figée par SHA-256.
3. **Une mesure par lettre**, sans clair d'époque : log-vraisemblance moyenne par lettre du décodage mécanique (modèle de lettres
   d'ordre 4 en espagnol du XVIe s., appris sur des textes étrangers à ces lettres), codes et signes non lus = coupures.
   200 témoins : 100 clés à consonnes permutées, 100 à voyelles et marques de voyelle permutées (cycles sans point fixe si possible).
   Témoin croisé : chaque clé sur l'autre lettre.
   **Critère** : clé vraie au-dessus des 200 témoins ET écart >= 4 écarts-types des témoins de chaque famille.
4. **Lecture** ensuite : mots sûrs / probables {x} / restitués [x] / non lus. Taux = sûrs / mots chiffrés.
   Pas de clair d'époque : la règle des 0,85 en caractères ne s'applique pas ; on dit « clé qui convient », pas « lu », sous 95 %.
5. Écart connu : l'empreinte du gel ne quitte pas la machine (aucun envoi autorisé).
