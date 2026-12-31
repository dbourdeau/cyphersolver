# 2e avenant HD au protocole udlap-slp (31/12/2026), écrit et haché AVANT l'ouverture des scans HD de 4976 et 5087

Le protocole, le critère et les résultats de #5680 et de la 2e passe (2790, 3887) ne changent pas. Je n'ai pas ouvert ces deux scans.

## Ce que les images peuvent trancher
| point | lecture de #5680 | ce que la table de 1886 décalée ferait attendre (connu d'avance : biais possible de ma part) |
|---|---|---|
| 4976, groupe et marque | 2534 puis « 1 centavos » | 1574 = creer ; 1cs = 1re personne du présent, donc creo |
| 4976, groupe et marque | 2385 puis 3 | 1425 = conocer ; 3cs = 3e personne du présent, donc conoce |
| 4976, signes après 43 et 3 | signe pesos | cs |
| 5087, les 10 groupes | 5545 5190 1395 1156 1172 1219 1226 1341 1307 1213 | primer, (párrafo), y, de, el, ig, io, ta, p, ia |
| les deux feuilles | aucune glose vue | une glose au crayon trancherait le mot |

Règle pour l'hypothèse « Creo que lo conoce Ud. mejor que yo » contre la notice (« creer », « conmueve ») :
- Lecture des nombres confirmée si les deux copistes et l'arbitre lisent 2534, 1, 2385 et 3, et si l'arbitre dit « sûr » pour chaque chiffre. Un seul « probable » : à dire.
- Affaiblie si 2385 se lit autrement. Dans l'ordre alphabétique du livre, conmover tomberait entre congreso (1415) et conocer (1425), soit un nombre de 2376 à 2384 sur la feuille :
  un dernier chiffre douteux compte donc beaucoup. Affaiblie aussi si la marque 1 se lit autrement.
- Même confirmés, les nombres disent ce que la feuille porte et ce que la table de 1886 en fait. Ils ne prouvent pas ce que Díaz voulait dire (erreur du chiffreur possible).
  L'hypothèse reste une hypothèse, sauf glose lisible.

## Copies
Deux copistes neufs, sans les copies précédentes, sans clé, sans notice, sans savoir quels passages comptent. Feuilles entières. Un arbitre neuf, sans les copies ni les lectures attendues,
regarde les écarts entre copistes, leurs doutes, les écarts avec #5680 et les passages du tableau, posés comme questions ouvertes. Copies et arbitrage hachés avant la mesure.

## Mesure, une seule fois
`mesure.py` de #5680, inchangé, critère inchangé, avec 4976 et 5087 relus et 2790 et 3887 tels que relus en 2e passe. `steps.py`, inchangé, avec les paires de la 2e passe où l'on
remplace les nombres relus ; aucun mot n'est changé, conmover et creer compris (les mots de la notice restent dans les paires).
Dit d'avance : si aucun nombre ne change, le résultat sera le même au chiffre près, donc encore « non atteint » (meilleur témoin 0,80 : la marge de 0,30 demanderait S = 1,10).
Ce serait une vérification de la copie, pas une confirmation indépendante : mêmes feuilles, même table. Résultat donné tel quel, même s'il baisse. Sans relecture humaine.
