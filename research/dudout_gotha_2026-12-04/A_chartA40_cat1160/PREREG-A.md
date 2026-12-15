# PREREG-A — Gotha FB, Chart. A 40 (1567) : test pré-enregistré de la clé du f. 186a sur les mots de la « Geheimsprache »

Rédigé le 2026-12-04 AVANT d'appliquer la clé aux transcriptions aveugles. Horodatage : PREREG-A.md.tsr.

## Clé
Clé transcrite sur f. 186a (alphabet clair au-dessus, alphabet secret dessous ; signée « Albrecht Krauss[en] » ?) : substitution
RÉCIPROQUE a↔m, b↔k, c↔z, d↔s, e↔i, f↔h, g↔l, n↔t, o↔r, p↔u(v) ; q, w, x inchangés (mesure/K186a.tsv).
Écart déclaré : un seul mot (« Vorhiddro ») a été lu avec cette clé avant ce PREREG, en vérifiant la lecture de la clé.

## Unités de contrôle
Mots secrets transcrits identiquement (forme normalisée, 1re option des crochets) par les deux passes aveugles sur le même folio,
ET portant une glose lisible sans « ? » dans les deux passes (gloses anciennes : crayon moderne ou encre brune — décodage
indépendant de notre clé). Pas d'arbitrage ici : la sélection se fait sur la concordance des passes, pas sur la clé.

## Références figées (sha256)
| Objet | sha256 |
|---|---|
| mesure/K186a.tsv | cdfe846c38f8c82caa94147226e62d57cff04181be87bca9ec02cdae7191e6b3 |
| mesure/passe-A.tsv | b3132dbbd3a30d389164652d1e71a6f93639bc5df21f65f2bc3f6d41dedc245d |
| mesure/passe-B.tsv | 7d3afc99dc46d4128a72e946f5b98f6e9951ea4fd9a880a75b3d4ee2fffd95bc |
| mesure/measure.py | 43a884f518cb0f2598b56af6444a775cd4270fc2b3d57850da47d859cf8f0f2f |

## Mesure unique
python3 mesure/measure.py mesure/K186a.tsv mesure/passe-A.tsv mesure/passe-B.tsv
Unité réussie si 1 − Levenshtein(décodé, glose)/longueur max ≥ 0,75 (minuscules, äöü→aou, j→i, v→u, y→i, doubles réduites).
MESURE = unités réussies / unités. Témoins : 200 clés où les valeurs claires sont permutées entre les signes (graine 20261204).
**Réussite : MESURE ≥ 0,85 ET ≥ max témoins + 0,30.** Jamais assoupli.
