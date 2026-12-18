> **Status (added 2026-12-18):** the recommendation (keep V1 for 13 November) was not followed: the team chose the xshape the same day (semester journal, S8). Kept as the trace of that choice.
> **Date of the study:** 2026-11-02. **Language:** French.
> **Where things are now:** The built design is [xshape v8](https://github.com/Dash-organisation/dash-cad/blob/main/CHANGELOG.md) in `dash-cad`. The choice is described in the [semester journal](../../journal/2026-autumn_semester-journal.md). The slides cited are not published.

# DASH-01 — Pied V2 (X inversé) ou pied V1 : que décider avant le 13 novembre ?

Nov 2, 2026 · @TK

## Décision en 30 secondes

**Garde le pied V1 (cheville bloquée) pour les premiers tests et pour le 13 novembre, mais continue V2 après : le X inversé tient sa promesse sur la platitude du pied.** Correction par rapport à ma première version, qui disait le contraire : j'avais forcé la hanche à rester à hauteur exactement constante, ce qui pénalise V2 à tort. En laissant le tibia bouger par rapport à la cuisse et la hanche varier de ±1 cm, V2 garde le pied plat trois fois plus longtemps que V1.

1. **Pied plat plus longtemps (confirmé).** Avec ±1 cm de variation de la hauteur de hanche, la semelle reste plate sur 0.18 m de course de hanche avec V2 nouveau, 0.25 m avec V2 ancien et 0.06 m seulement avec V1. Avec ±2 cm : 0.23, 0.34 et 0.11 m.
2. **Charge de tige faible pendant ce pied à plat.** De −0.6 F (appui au talon) à +1.6 F (bout du pied) pour V2 nouveau, soit 116 N au plus debout par jambe, contre 427 N en traction avant. V2 ancien montait à 11 F.
3. **Pas prêt pour le 13.** Il reste 11 jours ; ton plan chiffre au moins 7 jours de redesign et d'usinage, puis 4 jours pour assembler et tester, sans marge. La tige frise la pushrod (0.5 à 0.8 mm), le workspace perd 14 % en x, et le conditionnement du Jacobien tombe à 99 si l'appui est tout au bout du pied (3 à 4 au talon et à mi-semelle).

**Pourquoi V1 quand même pour le 13 :** V1 a déjà tenu debout et ne demande rien à fabriquer. V2 apporte un gain réel mais ne laisse aucune marge pour une deuxième itération avant la démo.

**Pour le 13 novembre :** option A (debout, sur la corde) réaliste avec V1 ; option B (jambes en l'air) possible avec V1 si la dynamique tourne ; option C (marche assistée) hors de portée dans les deux cas. **Ensuite :** reprendre V2 en mettant A plus haut sur le fémur (0.20 m au-dessus du genou : fenêtre de pied plat de 0.24 m) et en gardant V1 comme plan B ; une semelle V1 plus grande reste le test le moins cher de l'idée « grande surface ».

## Ce qu'on compare

Trois montages, définis d'après tes diapos (midterm V2, diapos 6, 10, 14, 15 ; présentation « explications », diapos 5 et 6) et le modèle CAD exporté. Je lis « pied V+ » comme le pied **V1** : plat, fixé sur la cheville, plus petit.

|  | V1 (cheville bloquée) | V2 ancien (tige au talon) | V2 nouveau (X inversé) |
| --- | --- | --- | --- |
| Cheville | bloquée en position neutre par un tube carbone ; pied rigide sur le tibia | fermée par la tige d'Achille (quatre-barres) | idem |
| Attache de la tige | aucune tige d'Achille | cuisse, 65 mm sous le genou → talon | cuisse, 61 mm au-dessus du genou et 26 mm derrière l'axe → pied, 13 cm devant la cheville ; deux tiges |
| Charge de la tige, debout, par jambe | — | 427 N en traction | 116 N en compression (58 N par tige) |
| Surface de contact | petite | grande | grande |
| Statut | a déjà tenu debout ; ne marche pas bien | casse (pièces imprimées, jeu) ; le robot ne tient pas debout | à concevoir : au moins une semaine de redesign et d'usinage |

## Le calendrier jusqu'au Swiss Robotics Day

*Chart: V2 laisse 4 jours pour assembler et tester ; V1 n'a rien à fabriquer (d'après tes diapos midterm (15, 17, 18, 19) · dates : 2 nov. = aujourd'hui, 13 nov. = Swiss Robotics Day)*

Le chemin V2 consomme les sept premiers jours rien qu'à concevoir et usiner : ta diapo 15 chiffre « au moins une semaine » pour les pièces, les plaques aluminium et la goupille. Il reste alors quatre jours pour assembler et tester debout. Le chemin V1 ne demande aucune fabrication : les tâches de ta diapo 18 sont l'interrupteur d'arrêt matériel, une nouvelle pose initiale et l'essai debout. Les délais de livraison et d'usinage ne figurent pas dans tes diapos : je suppose que V2 démarre aujourd'hui, ce qui est le cas le plus favorable.

## L'hypothèse de V2 : la semelle reste plate plus longtemps

*Chart: Pied à plat : V2 tolère 0.18 m de course de hanche à ±1 cm, V1 0.06 m (calcul du modèle · semelle plate, tibia libre par rapport à la cuisse · A à 26 mm derrière l'axe, B à 13 cm · V1 = cheville bloquée dans le même modèle CAD)*

Ton intuition est juste : V1 a un angle cheville–tibia fixe, donc la semelle n'est plate que pour un seul angle de tibia, alors que V2 peut garder la semelle plate sur une plage bien plus large. Les deux moteurs (came et cuisse) donnent deux degrés de liberté. Imposer « semelle plate » en retire un : il reste une courbe de positions possibles pour la hanche, et le tibia bouge par rapport à la cuisse tout le long. Le graphique montre la hauteur de la hanche sur cette courbe.

- **Avec ±1 cm de variation de la hauteur de hanche :** pied plat sur 0.06 m pour V1, 0.18 m pour V2 nouveau (3 fois plus) et 0.25 m pour V2 ancien. Avec ±2 cm : 0.11, 0.23 et 0.34 m.
- **Forme de la courbe :** celle de V1 est une pente, la hanche s'abaisse d'environ 80 mm sur 0.18 m de course. Celle de V2 nouveau est presque horizontale : ±2 mm sur 0.13 m, puis elle plonge du côté talon.
- **Charge de la tige pendant ce pied à plat :** de −0.60 F (traction, appui au talon) à +1.60 F (compression, appui au bout du pied) pour V2 nouveau. V2 ancien monte à 11 F en traction avec l'appui au bout du pied.
- **Limites :** la courbe de V2 nouveau s'arrête à 0.15 m devant la cheville et 0.13 m derrière (limites articulaires du modèle). Le calcul est quasi statique : la commande devra suivre cette courbe en réglant le genou avec le moteur de came, ce que je n'ai pas testé en dynamique.

### Si on impose une hauteur de hanche strictement constante

*Chart: Hanche à hauteur constante : inclinaison du pied voisine pour V1 et V2 (calcul du modèle · hanche à hauteur strictement constante de 0.807 m · à titre de comparaison)*

Ma première analyse imposait 0.807 m exactement. Dans ce cas les trois montages donnent des inclinaisons voisines (V2 nouveau de +10.8° à −11.2°, V1 de +10.2° à −13.9°) et je concluais que V2 n'apportait rien. **C'était le mauvais critère :** il force la hanche à suivre une droite que la courbe de pied à plat ne suit pas, et il m'a fait écrire à tort que de petites variations de hauteur ne changeaient rien.

### Plus de gain, plus de platitude, plus d'effort

La tige est un levier. Le gain G = (angle de cheville) / (angle de genou) est le rapport de deux bras de levier : celui de A autour du genou (a) et celui de B autour de la cheville (b). L'effort de tige est N = M / b, avec M ≈ 15 N·m le moment du sol autour de la cheville, donc N = M × G / a : **plus la tige aplatit le pied, plus elle travaille.** Rapprocher B de la cheville ou monter A sur le fémur augmente le gain.

| Réglage | Longueur de tige | Fenêtre à ±1 cm / ±2 cm | Hauteur de hanche sur la courbe | Effort de tige (min … max) |
| --- | --- | --- | --- | --- |
| V1 (cheville bloquée) | — | 0.06 / 0.11 m | 80 mm | — |
| V2 nouveau, B à 16 cm | 526 mm | 0.16 / 0.20 m | 46 mm | −0.49 … +1.31 F |
| V2 nouveau, B à 13 cm (nominal) | 527 mm | 0.18 / 0.23 m | 41 mm | −0.60 … +1.60 F |
| V2 nouveau, B à 10 cm | 529 mm | 0.22 / 0.26 m | 34 mm | −0.78 … +2.07 F |
| A à 0.20 m au-dessus du genou, B à 13 cm | 654 mm | 0.24 / 0.33 m | 26 mm | −0.65 … +1.72 F |
| A à 0.20 m au-dessus du genou, B à 10 cm | 653 mm | 0.25 / 0.35 m | 33 mm | −0.84 … +2.25 F |

Monter A à 0.20 m au-dessus du genou (un nouveau trou sur le fémur) élargit la fenêtre de 0.18 à 0.24 m pour un effort de tige de +1.7 F au plus, mais la tige passe à 0.65 m : flambage et interférences à revoir. Passer B de 13 à 10 cm gagne 0.04 m de fenêtre pour +0.5 F. Dans tous les cas on reste très en dessous de l'ancien montage (jusqu'à 11 F).

## Ce que le modèle dit du reste

Mêmes poses, mêmes limites articulaires et même maillage de pied pour les trois montages (V1 = cheville bloquée à son angle debout dans le modèle CAD) : seule la liaison de cheville change.

| Mesure | V1 | V2 ancien | V2 nouveau |
| --- | --- | --- | --- |
| Aire atteinte | 0.162 m² | 0.152 m² | 0.128 m² |
| Étendue en x à extension maximale | 0.70 m | 0.98 m | 0.85 m |
| Hauteur de hanche maximale | 0.870 m | 0.886 m | 0.873 m |
| Course de hanche à pied plat, ±1 cm de hauteur | 0.06 m | 0.25 m | **0.18 m** |
| Hauteur de hanche sur la courbe de pied plat | 80 mm | 106 mm | **41 mm** |
| Conditionnement du Jacobien debout, appui au talon | 3.1 | 3.1 | 3.0 |
| … appui à mi-semelle | 3.5 | 16 | 4.4 |
| … appui au bout du pied | 5.3 | 2.9 | **99** |
| Excursion de la cheville | 0° (bloquée) | 87° | 35° |
| Effort de tige, pied à plat, appui n'importe où sur la semelle | — | −11 à +4 F | −0.6 à +1.6 F |

**Lecture :** V2 nouveau est le seul à combiner un pied plat sur une longue course (0.18 m à ±1 cm), une courbe de hanche presque horizontale (41 mm) et une charge de tige faible. Ses points faibles : un domaine plus petit en aire et en x, et un conditionnement très mauvais (99) seulement quand l'appui est tout au bout du pied ; au talon et à mi-semelle il est aussi bon que V1. Au bout du pied il dépend de B : 22 pour B à 10 cm, 99 à 13 cm, 21 à 16 cm, 12 à 20 cm.

## Matrice de décision

Chaque case renvoie à sa preuve. « Avantage » dit quel montage gagne sur ce critère ; « — » veut dire qu'on ne peut pas trancher avec ce que j'ai.

| Critère | V1 (garder pour le 13) | V2 nouveau | Avantage | Preuve |
| --- | --- | --- | --- | --- |
| Tenir debout pour le 13 novembre | a déjà tenu debout | à fabriquer : 7 jours puis 4 jours pour assembler et tester | V1 | diapos « explications » 6 ; midterm 15, 19 |
| Surface de contact et stabilité debout | petite | grande | V2 | diapos 6 et 10 |
| Pied plat pendant l'appui (±1 cm de hauteur de hanche) | 0.06 m de course | 0.18 m de course | V2 | graphique « L'hypothèse de V2 » |
| Domaine atteignable | 0.162 m², étendue x 0.70 m | 0.128 m², étendue x 0.85 m | partagé | tableau « Ce que le modèle dit » |
| Conditionnement debout | 3.1 (talon), 3.5 (mi-semelle), 5.3 (bout) | 3.0, 4.4 et **99** au bout du pied | V1, légèrement | même tableau |
| Charge sur les pièces imprimées | charge du blocage de cheville non documentée | −0.6 à +1.6 F pied à plat, 116 N au plus debout (58 N par tige) ; 427 N en traction avant | — | statique du premier document |
| Interférences | aucune connue | pushrod à 0.5–0.8 mm, deux tiges à loger | V1 | contrôle 3D du premier document |
| Marche | « ne marche pas bien » | plus de pied plat, non validé en dynamique | — | diapos « explications » 4 et 5 |
| Réversibilité | rien à défaire | plaques aluminium et goupille usinées | V1 | midterm 15 |

V1 gagne sur quatre critères, V2 sur deux (la surface et le pied plat, ses deux arguments de départ), un critère est partagé et deux restent à trancher. Le calendrier, la fabrication et les interférences penchent pour V1 à court terme ; la platitude et la surface pour V2 à plus long terme.

## Plan recommandé

**Avant le 13 novembre**

1. **Préparer l'option A avec V1** : interrupteur d'arrêt matériel, nouvelle pose initiale, essais debout sur la corde (diapo 18 du midterm).
2. **Tester l'idée « grande surface » sans Achilles** : une semelle V1 plus grande, imprimée, montée sur la même cheville bloquée. Mesure : durée debout sur la corde, et résistance à une poussée latérale ou avant.
3. **Limiter V2 à du travail de bureau** (un ou deux jours, sans usinage) : caler A et B dans le CAD, essayer A plus haut sur le fémur (0.20 m au-dessus du genou) et B entre 10 et 13 cm, résoudre la pushrod, puis simuler la dynamique de V2 en lui faisant suivre la courbe de pied à plat.

**Après le 13 novembre : reprendre V2 seulement si ces conditions sont réunies** (seuils que je propose, à discuter) :

- conditionnement du Jacobien inférieur à 20 au bout du pied sur le CAD calibré (ou un appui qui ne va jamais jusque-là) ;
- au moins 3 mm de jeu à la pushrod avec les deux tiges installées ;
- simulation dynamique de V2 qui suit la courbe de pied à plat et en tire un gain de stabilité ou de marche sur V1 ;
- l'effort crête réel de tige relevé sur banc, avec une marge d'au moins 2 sur les pièces ;
- deux semaines de marge au calendrier, pour une seconde itération.

**Si tu lances quand même V2 maintenant :** ne pas usiner avant le CAD calibré, choisir B entre 10 et 13 cm (16 cm réduit la fenêtre de pied plat à 0.16 m), garder V1 monté comme plan B rapide, et prévoir dès le départ le décalage en y de la tige pour la pushrod.

## Limites, questions ouvertes et sources

**Ce qui est solide :** la comparaison cinématique et statique des trois montages dans le même modèle CAD, et le calendrier tel que tes diapos le décrivent. **Ce qui ne l'est pas :** tout ce qui touche à la dynamique, aux impacts et à la marche. Rien n'est mesuré sur le robot.

### Questions à trancher

- **« V+ » est-il bien V1 ?** J'ai lu V1 : plat, fixé sur la cheville, plus petit. Si c'est un autre pied, la comparaison de surface change.
- **Dimensions et masse du pied V1,** et comment la cheville est bloquée (tube carbone : où, quelle section). Sans cela je ne peux pas chiffrer la charge du blocage ni la marge de stabilité debout de V1.
- **Pourquoi V1 « ne marche pas bien » :** manque de surface, ou manque de commande ? C'est ce qui décide si V2 répond au vrai problème.
- **Durée des tâches V1** (interrupteur, nouvelle pose initiale) et délai réel d'usinage des plaques V2 : ils décident de la marge restante.

### Limites du modèle

- **Pied V1 :** simulé avec le maillage de pied du modèle CAD (semelle de 0.28 m), cheville bloquée à son angle debout. L'inclinaison du pied ne dépend pas de la taille de la semelle, mais la marge de stabilité oui : elle n'est pas calculée ici, la position du centre de masse du robot entier n'étant pas documentée (NOT DOCUMENTED).
- **Pied à plat :** calcul quasi statique, liens rigides et sans masse. Il suppose que la commande suit la courbe en réglant le genou avec le moteur de came ; les bornes (0.15 m devant, 0.13 m derrière pour V2 nouveau) sont celles des limites articulaires du modèle. Les impacts « plus doux » annoncés pour V2 ne sont pas évalués.
- **Hauteur de hanche constante :** n'est plus qu'une comparaison, voir la section « L'hypothèse de V2 ». Mon erreur initiale venait de là.
- **V2 nouveau :** A à 26 mm derrière l'axe (confirmé par toi), hauteur de 61 mm au-dessus du genou lue sur le CAD ; le conditionnement au bout du pied est très sensible à A et B.

### Sources

- Présentation midterm V2 : diapos 6, 8, 10, 14, 15, 17, 18, 19, 20, 35, 36. Présentation « explications » : diapos 2 à 6.
- Thèse Morand, §3.1 : cheville verrouillée par un tube carbone de 40 g.
- Calculs : `legkin.py`, `workspace.py`, `v1_compare.py`, `stance_path.py` (les deux premiers sont dans [`code/`](code/), les deux autres ne sont pas publiés) ; premier document, [« Achilles en compression »](2026-11-02_achilles-compression_vs_heel.md), pour les efforts, le flambage et les interférences.
