# PREREG n° 2 — haye-1705 : clé 1705 figée, testée sur 262116 (TKUA Nederlandene 1704)
Date : 2026-12-02. Agent Opus (fil 🔓). Écrit et horodaté AVANT toute transcription de 262116 ; aucune image de 262116
n'a été ouverte par l'agent ; aucune glose de 262116 n'a été lue. Test distinct du PREREG-H1705 (FAIL), qui reste inchangé.

## Clé figée (décidée par l'orchestrateur avant tout regard sur 262116)
- key/KEY-ALL.json = **e5325266eb238fddf966e563725b6ea0692c516b9ed1d08c2f8d97b1b9b963cd** (251 valeurs ; 1705 seul :
  262119 ×12 demi-pages + 262118 ×5). Aucune retouche.
- La fusion 1700+1705 ne sera calculée qu'APRÈS la mesure, comme comparaison descriptive non décisive.

## Outils figés
- tools/measure2.py b4d67d808f5ce27fc83932945762e338de4e29806405b391828f84a5c9853f9a ; metric.py 55176a51…4d92 ;
  align.py 1de2958b…cc28 ; common.py b81b1b96…9ebb ; merge.py f505117e…1d91c.

## Règle de choix de la portion (fixée avant transcription)
- Univers : les 25 demi-pages glosées listées par 🔎 pour 262116, dans l'ordre des numéros d'image :
  44g, 44d, 45g, 45d, 46g, 60g, 60d, 72g, 77g, 77d, 78g, 78d, 85g, 91g, 91d, 102d, 124g, 124d, 141g, 141d, 161d, 162g,
  365g, 365d, 542g.
- **Portion = les 8 premières** : 44g, 44d, 45g, 45d, 46g, 60g, 60d, 72g (fichiers k044…k072, identifiants kNNNg.LNN).
- Extension mécanique : si le transcripteur des gloses compte < 300 lettres de glose au total (compte seul, sans contenu),
  ajouter les demi-pages suivantes de la liste, dans l'ordre, jusqu'à ≥ 300. Une demi-page sans chiffre est ignorée.
- Transcription : nombres en aveugle (sous-agent, brief BRIEF-NOMBRES, dossier transcription/t2) ; gloses par un autre
  sous-agent (BRIEF-GLOSES, dossier transcription/g2), compte rendu sans contenu ; canon par tools/merge.py
  → transcription/T-1704.txt ; manifeste measure/FREEZE2.sha256 posé AVANT la mesure (l'agent ne lit pas g2).

## Mesure UNIQUE
- `python3 -I tools/measure2.py transcription/T-1704.txt key/KEY-ALL.json <pages retenues>`.
- Statistique S identique au PREREG-H1705 (accord caractères par alignement monotone, groupes valués) ; 200 témoins par
  permutation des valeurs de KEY-ALL (graine 20261202).
- **Critère** : S ≥ 0,85 ET S ≥ max(témoins) + 0,30 → PASS ; sinon FAIL. Mesure unique, pas de retouche, portion grillée.
- Rapportés, non décisifs : S par page, couverture des groupes.

## Puissance (déclarée)
Calibration 1705 : 0,74-0,87 (moy. 0,81) ; 1re mesure 0,796. Clé KEY-ALL plus large (251) mais bruitée. Un FAIL reste
probable même si le nomenclateur est le même ; un écart 1704/1705 de la clé (homophones ajoutés) réduirait encore S.
