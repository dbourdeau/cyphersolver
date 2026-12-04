# PREREG-B — Gotha FB, Chart. A 142 f. 219 (Lyßmann à J. E. Gerhard, 9/2/1649) : test pré-enregistré de la clé K1

Rédigé le 2026-12-04, AVANT d'appliquer K1 à la portion de contrôle arbitrée. Horodatage RFC 3161 : PREREG-B.md.tsr.

## Système supposé
Substitution simple de lettres (allemand ; latin en clair autour), quelques signes à deux valeurs possibles
(confusions de formes dans la transcription : b t/d/g ; t c/f ; f l/m ; d d/k ; l d/j/i ; ß t/tt).

## Portions
- Apprentissage : 219r L8–L18 (points 1–4). Clé K1 tirée UNIQUEMENT des paires de K1-paires-apprentissage.tsv.
- Contrôle : 219r L19–L31 (points 5–8) + 219v L1–L8 et L21–L26 (numérotation de la passe A).
- Transcription : deux passes aveugles (aveugle/passe-A.txt, passe-B.txt), arbitrées selon REGLE-ARBITRAGE.md
  (sha256 91a349f13a17819347caf583a96ec486155e5a1aa9033a73a81a9704398dc660) ; 74 arbitrages dans RECONCILE.tsv, faits sur la forme.
- Écart déclaré : passe exploratoire de l'agent principal (T1-passe1-brut.txt) avec clé partielle entrevue sur tout le texte.

## Références figées (sha256)
| Objet | sha256 |
|---|---|
| mesure/K1.tsv | 5565e4e297c462ebbdce7e05f2daf6b92a50493254659fafbb8832969da93591 |
| mesure/T-arbitree.tsv | 236e8ce94fdfbfcb1301e37a13743e1abf43981528fe942bf3c6e40e0645a753 |
| RECONCILE.tsv | c0cb94ffb6b1cbd230c12a9ce0f1b455e6ca66374f95ce0092baf55cf1a8474d |
| mesure/measure.py | f98d7196f3ea9277ded524e2c97c1a002eb1f0f32047224778feb016dc33ed16 |
| mesure/mklex.py | f41349d83a65e7e24dab3e842b0657dd440a0314fc5ee6a6b62b6c4f855af9ae |
| mesure/lexique-de.txt (677 063 formes : enz/german-wordlist + textes allemands déchiffrés du dossier DECODE de cyphersolver, fréquence ≥ 2) | b53a9622afebf576338fd948e0c9dbb9a3756026bd5505090badb16e73e2df21 |

## Mesure unique
python3 mesure/measure.py mesure/K1.tsv mesure/T-arbitree.tsv mesure/lexique-de.txt
MESURE = jetons de contrôle dont au moins une lecture permise par K1 est un mot du lexique (normalisation : minuscules,
äöü→aou, ß→ss, j/y→i, v→u, th/dt→t, lettres doublées réduites) / tous les jetons de contrôle (un jeton avec « ? »
ou un signe absent de K1 compte comme échec).
Témoins : 200 clés où les ensembles de valeurs de K1 sont permutés entre les signes (graine 20261204).
**Réussite : MESURE ≥ 0,85 ET MESURE ≥ max des témoins + 0,30.** Jamais assoupli ; un échec est consigné tel quel.
