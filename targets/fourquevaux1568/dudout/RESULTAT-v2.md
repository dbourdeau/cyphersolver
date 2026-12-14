# RÉSULTAT v2 — mesure unique (02/12/2026, soir) — **RÉUSSITE**
Protocole : PREREG-fourquevaux-v2.md (sha256 5dc9aad7…acfb8, freetsa 16:41:11 GMT, vérifié inchangé) + ADDENDUM-PREREG-v2.md (écarts E1-E5 déclarés avant la mesure). Lancement décidé par Brice (« oui lance fourquevaux v2 »).
Crédit : Musée national et domaine du château de Pau ; photographies B. Lécussan. 🔴 Images privées.

## Chaîne de gel
| Étape | Fichier | Horodatage freetsa (GMT) |
|---|---|---|
| Relevé aveugle v2 (sous-agent Opus, sans clé ni clair) | transcription/SHA256-RELEVE-V2.txt (RELEVE-V2 6ac32910…99cb) | 17:26:59 |
| Clé v2 (P1-L01..L30 seulement) | SHA256-KEY-v2.txt (KEY-v2 861afff7…e58f) | 17:29:36 |
| Manifeste (PREREG, ADDENDUM, KEY, TRAIN, REF, RELEVE, SIGNES, mesure_v2, align_v2) | MANIFEST-v2.sha256 (sha256 773380b5…5bdc) | 17:30:17 |
Mesure lancée après `shasum -c MANIFEST-v2.sha256` (tout OK) : `python3 -I tools/mesure_v2.py KEY-v2.json transcription/RELEVE-V2.txt REF-V2.txt --mesure` (une seule exécution, 44 min).

## Mesure
| Grandeur | Valeur |
|---|---|
| Portion de test | p. 1 L31-L39 + p. 2 L01-L36 (jamais transcrites ni décodées avant) |
| Signes de test | 1 852 |
| Lettres décodées / lettres de référence alignées | 1 948 / 1 977 (≫ 300) |
| Taille de la clé | 50 entrées : 38 lettres ou groupes de lettres, 11 codes de mots (que, qui, le(s), ce, faict, pour, par, leur, Sa Majesté, comme, armes), « . » nul |
| **Accord en caractères** | **0,874** |
| Meilleur témoin (200 clés permutées, graine 2568) | 0,309 (moyenne 0,274) |
| Critère ≥ 0,85 ET ≥ témoin max + 0,30 (= 0,609) | **RÉUSSITE** (marge sur le seuil 0,024 ; sur les témoins 0,566) |
→ **Clé v2 validée** au sens du protocole. Portion p. 1 L31+ et p. 2 **dépensée**. p. 3 reste neuve (réserve).

## Descriptif post-hoc (non décisif)
- Mots de la référence alignée (tools/mots_posthoc_v2.py → MOTS-POSTHOC-v2.txt) : 419 mots, **277 exacts (66 %)**, 117 à moitié ou plus, **25 manqués (6 %)**.
- Par moitiés : jusqu'à « …en paix et tranquilité » (200 mots, 920 lettres) 4 manqués (**98 %**) ; ensuite (219 mots) 21 manqués (90 %).
- Cause de la baisse en fin de p. 2 (constat après mesure) : **dérive d'étiquetage du relevé** à partir de P2-L18 environ : le signe u/v (ʒ à hampe) est noté `Zh` au lieu de `Z` (P2-L01..L17 : Z 41 / Zh 2 ; P2-L18..L36 : Z 3 / Zh 40), d'où « pfblier » pour « publier ». Ce n'est pas une erreur de clé ; non corrigé (pas de nouvel essai).
- À l'entraînement, ꝏ barré (`OOb`, ϖ) = **a** et ꝏ à attaque montante (`OOa`) = **o** : l'hypothèse inverse de l'ADDENDUM-BIS-v1 est infirmée ; la confusion v1 venait du ꝏ barré, mal distingué du ꝏ fermé.
Fichiers : RESULTAT-v2.json, DECODE-TEST-v2.txt, MOTS-POSTHOC-v2.txt.
