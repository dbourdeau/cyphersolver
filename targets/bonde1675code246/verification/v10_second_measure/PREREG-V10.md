# PREREG v10 — KEY_v10 (mmcbratney) décalée, mesure sur 113R L19-L33 (H) — fil 🔓, 14/12/2026
Rédigé et haché AVANT tout décodage de H avec cette clé (SHA256SUMS-prereg.txt).

## Statut de H : DÉJÀ GRILLÉE
H = 113 d. L19-L33 (301 groupes, holdout_v1.txt) a été mesurée le 07/12 avec la table Système 2 de Kvant (PR #1432 : 0,748, non validé).
Cette mesure-ci est donc une SECONDE mesure sur un passage déjà brûlé, avec une clé d'origine différente (KEY_v10, gelée le 12/11 par
mmcbratney, md5 f780c0f3, sha256 46298112…) ; elle n'a pas la valeur d'un test vierge. Elle sert à (a) dire si KEY_v10 décalée prédit H aussi bien
que Kvant, (b) lire. Je connais le résultat de Kvant (0,748) et son détail (PR #1432) ; je n'ai jamais décodé H avec KEY_v10.

## Clé
KEY_v10.tsv inchangée. Règle de correspondance code 113R -> code v10, établie sur training_key.tsv (clé d'apprentissage, L01-L18 + 114L, sans H) :
9-32 : +10 ; 33-160 : +9 ; 161-169 : 168+((n-161) mod 3) ; autres codes sans valeur (212, 216, 218, 220, 224, 243, 246 …) ; w -> v. Script : build_key_shift.py.
Aucun réglage sur H. Une seule règle, aucune variante essayée.

## Mesure
measure.py (cyphersolver-holdout/1, copie locale scripts/), métrique « char », référence reference_v1.txt (identique à #1432, non corrigée),
seuil 0,85 ET marge +0,30 sur le meilleur témoin ; 1000 témoins (>= 200), graine 1676000 ; une seule exécution (fichier résultat écrit une fois).
Pas de commit/push (consigne) : l'ordre est prouvé par les mtime + SHA256SUMS-prereg.txt ; à publier plus tard par un tiers/Brice si utile.

## Pronostic (écrit avant)
v10 décalée ≈ table de Kvant sur 84/98 codes communs ; attendu 0,70-0,78 ; NON VALIDÉ au seuil 0,85.
