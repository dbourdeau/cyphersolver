# Protocole (haché avant la mesure)
- Clé : `key_marinus1641_origin-main.tsv`, copie inchangée de cyphersolver origin/main (af3a072d), établie sur d'autres lettres (1641, 1644). Aucune valeur ajustée ici : toute la pièce est donc tenue à l'écart.
- Aveu : l'agent principal a reconnu des mots à vue AVANT ce protocole. La mesure porte donc sur les premiers choix d'un lecteur aveugle qui n'a vu ni clé ni clair (`transcription_aveugle.tsv`), sans correction.
- Dernier groupe du passage 1 (32 ou 132) exclu.
- Mesure unique : log-probabilité moyenne par lettre, trigrammes lissés appris sur les lettres latines de Grotius d'avril 1637 (DBNL nos 3032, 3044, 3053), 6 passages séparés, v=u, j=i.
- Témoins : 200 permutations au hasard des 23 lettres sur la même grille mod 23 (graine 1637).
- Critère : la clé bat les 200 témoins ET z >= 4. Sinon : échec, rapporté tel quel.
