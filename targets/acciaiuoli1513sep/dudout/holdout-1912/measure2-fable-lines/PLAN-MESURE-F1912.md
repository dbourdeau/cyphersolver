# Plan de mesure F1912 (écrit et haché AVANT tout calcul de couverture) — 19/12/2026
Transcription : T-FABLE-NOUVELLES.txt = sortie de Fable 5.2 (run acciaiuoli1513sep-transcription-1912), normalisée mécaniquement
(première alternative de « a|b », « ? » retiré, [clair] retiré, [L#]→H, [A]→A ; AUCUNE autre retouche). Fable n'a reçu aucune valeur de clé.
Clé : key.tsv (#841) + key-hand.tsv tels que poussés dans la PR acciaiuoli1513sep (gelés avant ce run), sans amendement.
Écart : j'ai vu le décodage brut de ces lignes avant d'écrire ce plan ; ni la clé ni la transcription n'ont été modifiées depuis.
Mesure : scripts/m_cov_A3.py, lexique mesure/lexique-A3.txt, mots >= 4 lettres, 200 témoins, graine 20261219 (AVENANT-A3).
Critère A3 : VALIDÉE si S >= 0,55 ET S >= meilleur témoin + 0,20 ; SIGNAL si S > meilleur témoin ; sinon NON VALIDÉE. Une seule mesure.
Diagnostic non décisif en plus : même calcul sur T-FABLE-CONTROLE.txt (lignes déjà vues 1v L06-07, 2v L01-05).
