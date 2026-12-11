# Spec de transcription — chiffre « pigpen » de Wessel 1771 (AP Łódź 39/592/0/1.4/142)
Chaque signe = une forme de la grille « pigpen » (franc-maçon), avec ou sans point. 26 formes :
 O = carré fermé □        U = ⊔ (gauche+bas+droite, ouvert en haut)   n = ⊓ (gauche+haut+droite, ouvert en bas)
 C = ⊏ (haut+gauche+bas, ouvert à droite)   D = ⊐ (haut+droite+bas, ouvert à gauche)
 L = ⌞ (gauche+bas)  J = ⌟ (droite+bas)  r = ⌜ (gauche+haut)  7 = ⌝ (droite+haut)
 V = deux traits en V (pointe en bas)  A = ∧ (pointe en haut)  < = pointe à gauche  > = pointe à droite
NOMBRE DE POINTS (0, 1 ou 2) : suffixe vide = aucun point ; « * » = UN point ; « ** » = DEUX points (ex. U = ⊔ nu, U* = un point, U** = deux points). Compter les points avec soin : un signe à deux points est un autre signe qu'à un point (v1 a échoué à cause de cette confusion). Un point isolé hors d'un signe (ponctuation) : jeton « . » à part. Un trait court dans le signe ou un point + tache : noter « ? ».
Signe illisible : « ? ». Écriture inclinée, traits parfois liés : juger la FORME, pas l'inclinaison.
Séparer les signes d'un mot par des espaces simples, les mots par « / » ; une ligne de signes = une ligne de sortie.
Exemple vérifié (scan 27, colonne droite, ligne sous « sessya w sprawie Ś. Gostyń ») : « sessya » = U** L U** U** V O* (U avec 2 points ; L nu ; V nu ; O avec 1 point ; à revérifier).
Méthode : recadrer chaque ligne avec PIL (python3, PIL disponible), agrandir ×4 ou plus, lire signe par signe ; ne rien deviner d'après le sens.
