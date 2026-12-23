# Protocole, contrôle aveugle de la lettre A de Rossi (4/11/1537), c. 31r-31v, captures de Brice (23/12/2026)
Écrit avant toute lecture aveugle et avant l'ouverture de transcription_A.txt (seule sa légende a été lue).
Exposition : l'agent principal a vu les 60 premiers caractères des lignes de holes.md et key.tsv. Il n'est donc pas aveugle aux trous. La lecture est confiée à un sous-agent Opus neuf qui ne reçoit que les 36 découpes, la légende des formes (sans valeurs) et un ordre de passage ; ni la clé, ni la lecture, ni la raison de l'ordre.
1. Lignes attendues : L01-L22, V01-V14. Lignes à trous d'abord : L02 L03 L05 L06 L08 L10 L11 L12 L17 L20 L21 L22 V02 V03 V07 V14, puis le reste.
2. Le sous-agent écrit lecture-aveugle.txt ; gel par SHA-256 avant l'ouverture de nos signes.
3. Alignement (Needleman-Wunsch) avec transcription_A.txt du commit efc041d7423. Pc et Po comptent comme P. # et H comptent comme une même classe (la clé les sépare par contexte), I et : adjacents valent I:. X/Y : premier choix compté. Compter accords, substitutions, manques, ajouts.
4. Chaque écart est revu sur l'image (non aveugle). Une correction de signe n'est retenue que si l'image la montre nettement. Un trou n'est comblé que si (a) la lecture aveugle donne les signes, (b) la clé inchangée donne un mot italien, avec au plus une lettre restituée et marquée. Sinon il reste.
5. d/t : accord Pc=d, Po=t de la lecture aveugle avec dt_ledger.tsv, rapporté tel quel, sans changer la lecture.
6. Comptes avant/après par la règle du dossier (mots lus / total, probables = trous). Aucun changement du chiffre de la lettre B.
