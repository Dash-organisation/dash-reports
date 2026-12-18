> **Status (added 2026-12-18):** study on the Fusion export v36, with A 26 mm behind the thigh axis. The design that was built is xshape v8, and these numbers were not recomputed on it. The xshape robot then stood without control on 11 November and with the STAND-08 policy in December (semester report, chapter 5).
> **Date of the study:** 2026-11-02. **Language:** French.
> **Where things are now:** The built design is [xshape v8](https://github.com/Dash-organisation/dash-cad/blob/main/CHANGELOG.md) in `dash-cad`. The code and the figures of this study are in [`code/`](code/) and [`figures/`](figures/).

# DASH-01 — Achilles en compression (fémur → pied) vs Achilles au talon

Nov 2, 2026 · @TK

## Résumé en 30 secondes

**La tige en compression supprime le problème du lug imprimé : debout, l'effort passe de 427 N en traction à 116 N en compression. En revanche, elle réduit le workspace et rend la pose debout presque singulière pour le mouvement vertical du pied.** Tous les chiffres viennent d'un modèle cinématique et statique de la jambe gauche, calculé sur l'export CAD `EXPORT_assembly-v36_closed`, avec A à 26 mm derrière l'axe de la cuisse ; rien n'est encore mesuré sur le robot.

| Ce qu'on regarde | Tige au talon (actuel) | Tige fémur → pied (nouveau) |
| --- | --- | --- |
| Effort dans la tige, debout, 74 N par jambe, appui au bout du pied | 427 N en traction (5.75 F) | **116 N en compression (1.56 F)** |
| Même chose en appui sur une jambe (148 N) | 854 N en traction | **232 N en compression** |
| Pire cas sur toute la plage d'appui, frottement μ = 0.5 | 12.5 F en traction | 1.85 F en compression |
| Étendue en x à extension maximale | 0.99 m | 0.85 m (−14 %) |
| Conditionnement du Jacobien debout, appui au bout du pied (1 = idéal ; 3 à 4 au talon et à mi-semelle) | 2.9 | 99 |
| Marge de flambage du tube Ø14/Ø12 à 3 poids du corps, avec frottement | non concerné (traction) | coefficient 2.6 à 4.5 |

**Mon avis :**

- **À faire** si l'objectif est de ne plus casser le lug imprimé : la charge est divisée par 3.7 debout et par 3.5 à 9 sur la plage d'appui, et elle comprime la pièce au lieu de l'arracher.
- **À ne pas faire pour la performance :** le workspace rétrécit (−14 % en x, −16 % en aire) et, si l'appui est tout au bout du pied, le conditionnement du Jacobien est très mauvais (99) ; au talon et à mi-semelle il est aussi bon que V1. En contrepartie, le pied reste plat sur une course de hanche 3 fois plus longue que V1 (voir le second document, sur le pied V2).
- **Cette singularité dépend de la position exacte de A et de B :** en faisant varier A de ±6 mm en x et ±20 mm en z, le conditionnement debout au bout du pied passe de 18 à 1140. Il faut caler A dans le CAD avant de décider.
- **Avant de fabriquer :** résoudre la tige qui frôle la pushrod (0.7 mm), simuler la dynamique, et répondre à la question « cheville verrouillée ou fermée par la tige ? » (voir « Questions ouvertes », en bas).

## Le principe : où passe l'effort

*Diagram: Même pose, même force au sol : la tige passe de la traction à la compression (schéma à l'échelle, pose debout, jambe gauche · géométrie de l'export CAD)*

Le sol pousse le bout du pied vers le haut avec la force F. Le pied veut basculer autour de la cheville, et la tige doit retenir ce moment. Attachée 6 cm derrière la cheville (talon), elle a un bras de levier court : elle tire très fort. Attachée 13 cm devant la cheville, elle a un bras de levier plus long : elle pousse moins fort, et elle comprime au lieu de tirer.

- **Traction :** la goupille tire sur le bord de la pièce imprimée, qui s'arrache (mécanique générale, pas un résultat de ce modèle).
- **Compression :** la goupille appuie contre la matière située derrière elle, ce qui est le cas favorable pour une pièce imprimée.
- **Attention :** le sens dépend de l'endroit où le sol pousse (voir « Le piège » plus bas).

## Géométrie et hypothèses : d'où viennent les chiffres

Les deux montages partagent la même jambe ; seuls les points d'attache et la longueur de la tige changent. Tout part de l'export `EXPORT_assembly-v36_closed.xml`, dont les boucles se ferment à moins de 1e-9 m en pose `q = 0`.

| Paramètre | Actuel (tige au talon) | Nouveau (fémur → pied) | Source |
| --- | --- | --- | --- |
| Attache sur la cuisse | 0.415 m le long de la cuisse, soit 65 mm sous le genou | A = (x −0.026 ; z −0.289) m dans le repère cuisse : 61 mm au-dessus du genou, 26 mm derrière l'axe | export MJCF ; trou lu dans `FemurLeft.stl` ; côté confirmé par toi |
| Attache sur le pied | talon : (−0.06 ; −0.0245) m dans le repère pied | B = (+0.13 ; −0.0245) m : 13 cm devant la cheville | ta demande ; la hauteur z est celle du talon (hypothèse) |
| Longueur de la tige | 512 mm | 527 mm | résulte de la fermeture à `q = 0` |
| Pose debout | cuisse 17.7° vers l'avant, tibia 30.5° vers l'arrière, semelle plate, hanche à 0.807 m | identique | calcul sur l'export |
| Point d'appui | bout de semelle x = +0.164 m ; talon x = −0.117 m | identique | mesh du pied |
| Charge | 15.14 kg pesés, soit F = 74.3 N par jambe | identique | thèse Morand, §3.1, tableau 3.1 |

**Comment A a été trouvé.** L'ancien trou d'Achilles est le perçage de 8 mm situé à 61 mm au-dessus de l'axe du genou dans `FemurLeft.stl`. J'ai recalé ce fémur sur la cuisse du modèle MuJoCo par ICP (écart médian 0.9 mm). Le recalage ne distinguait pas les deux orientations possibles du fémur : j'avais d'abord gardé celle qui met A 26 mm devant l'axe. Tu m'as confirmé que A est 26 mm derrière l'axe ; tous les chiffres de ce document ont été recalculés avec cette orientation. La hauteur de 61 mm au-dessus du genou vient du CAD, à confirmer.

**Comment c'est calculé.** MuJoCo ne sert que de moteur de cinématique : les deux boucles (genou à cinq barres, boucle d'Achille) sont refermées en résolvant les sites `connect` dans le plan x–z par Newton, résidu sous 1e-9 m. Les liens sont rigides, sans masse ni frottement ; la hanche en roulis reste à zéro ; le sol pousse verticalement, sauf dans le cas « cône de frottement » (μ = 0.5).

**Sensibilité.** À la pose debout, l'effort de tige ne dépend presque que de la position de B le long du pied : 2.00 F à 10 cm, 1.56 F à 13 cm, 1.28 F à 16 cm, 1.04 F à 20 cm. Déplacer A de ±6 mm en x ou de ±20 mm en z, ou B en hauteur de 10 à 40 mm sous l'axe de la cheville, change l'effort de moins de 0.02 F. En revanche, le conditionnement du Jacobien à la pose debout est très sensible : 99 pour A nominal et B à 13 cm, mais de 18 à 1140 quand A varie de ±6 mm en x et ±20 mm en z ; pour A nominal, il vaut 22 (B à 10 cm), 99 (13 cm), 21 (16 cm), 12 (20 cm).

## Statique debout : 116 N en compression contre 427 N en traction

Le pied est en équilibre sous trois forces : le sol (F, au bout du pied), la tige (N, le long de son axe) et la réaction de la cheville. En prenant les moments autour de la cheville, la réaction disparaît et il reste N.

```latex
N = -\frac{\vec r_P \times \vec F}{\vec r_B \times \hat u}, \qquad \vec a \times \vec b = a_x b_z - a_z b_x
```

N > 0 = compression ; r\_P et r\_B vont de la cheville au point d'appui et au point B ; u est la direction de la tige de A vers B. L'effort ne dépend donc que de deux bras de levier autour de la cheville :

| Bras de levier autour de la cheville | Valeur | Effort de tige = F × 0.204 / bras |
| --- | --- | --- |
| Force F au bout du pied | 0.204 m | — |
| Tige actuelle (talon) | 0.036 m | 5.75 F, en traction |
| Tige nouvelle (13 cm devant) | 0.131 m | 1.56 F, en compression |

La tige du talon est courte et inclinée : son bras effectif n'est que de 3.6 cm, d'où l'effort élevé. La nouvelle tige est presque verticale et attachée loin devant la cheville : son bras effectif est de 13.1 cm.

| Cas debout, appui au bout du pied | Actuel | Nouveau |
| --- | --- | --- |
| Effort de tige, 2 appuis (74 N par jambe) | 427 N en traction | **116 N en compression** |
| Effort de tige, 1 appui (148 N) | 854 N en traction | **232 N en compression** |
| Réaction au pivot de cheville, 2 appuis | 485 N | 44 N |
| Couples moteurs cam / cuisse, 2 appuis | −29.7 / −22.1 N·m | −3.3 / 1.3 N·m |

**Vérifications faites :**

- Deux méthodes indépendantes donnent le même effort : l'équilibre du pied, et le travail virtuel en faisant varier la longueur de la tige. Écart sous 1e-4 N par newton, sur 25 poses aléatoires et les deux architectures (contrôle refait avec A derrière l'axe : 30 poses aléatoires, écart 1e-6).
- Les Jacobiens (qui donnent les forces des moteurs) coïncident avec des différences finies à moins de 1e-7 (30 poses aléatoires, A derrière l'axe).
- Pour l'ancien montage, je trouve 5.75 F ; ton schéma indiquait 5.5 F.
- Le 2.6 F de ton schéma en compression correspondait à une attache à environ 7 cm de la cheville (mesurée en pixels). À 13 cm, on trouve 1.56 F.

## Le piège : le signe dépend de l'endroit où le sol pousse

*Chart: Le signe change à la verticale de la cheville ; le nouveau reste sous 1.6 F (calcul du modèle · F verticale, appui sur la semelle de x = −0.117 m à +0.164 m, pose debout)*

À la verticale de la cheville (x = −0.040 m), le sol n'exerce aucun moment sur le pied : la tige ne travaille pas, dans les deux montages. Devant la cheville, l'ancien montage tire fort (jusqu'à 5.75 F au bout du pied) et le nouveau comprime (jusqu'à 1.56 F). Derrière la cheville, c'est l'inverse : le nouveau montage repasse en traction, mais de seulement 0.59 F au talon, soit 44 N debout sur deux jambes.

- **Cône de frottement (μ = 0.5) :** la traction maximale du nouveau montage monte à 0.75 F, la compression maximale à 1.85 F.
- **Conséquence pratique :** dimensionner le lug de la nouvelle tige pour une traction d'environ 0.75 F, au cas où le talon toucherait, ou garder un contact au bout du pied.

## Étude du mouvement : le domaine atteignable

*Chart: Domaine atteignable : −14 % en x, et la tige passe de tirer à pousser (calcul du modèle, A à 26 mm derrière l'axe · ≈ 12 900 poses par architecture, pas 0.01 rad, cases de 3 cm · effort de tige médian pour 1 N vertical)*

Je balaie les deux moteurs (cam et cuisse) depuis la pose debout, par pas de 0.01 rad. Je garde les poses où le genou, la pushrod et la cuisse restent dans leurs limites d'export et où les boucles sont bien conditionnées : environ 12 900 poses par architecture. Chaque case de 3 cm porte l'effort de tige médian pour 1 N de force verticale, au point de contact (le bout le plus bas de la semelle).

- **Actuel :** rouge intense dans toute la bande d'appui (3.5 à 6 F en traction) ; le bleu n'apparaît que jambe repliée, quand le pied est levé.
- **Nouveau :** bleu doux (1 à 1.6 F) presque partout ; un léger rouge (0.3 à 1.1 F) en bas et à gauche, là où c'est le talon qui touche.

| Mesure | Actuel | Nouveau | Écart |
| --- | --- | --- | --- |
| Plage x du contact | −0.60 … +0.39 m | −0.51 … +0.33 m | — |
| Arc d'extension maximale | 1.28 m (étendue x 0.99 m) | 1.22 m (étendue x 0.85 m) | −5 % / −14 % |
| Hauteur de hanche maximale | 0.886 m | 0.873 m | −1.3 cm |
| Aire atteinte | 0.152 m² | 0.128 m² | −16 % |
| Excursion de la cheville | −67° … +20° | −31° … +4° | 87° contre 35° |

La même étude à hauteur de hanche fixée donne l'intervalle d'appui en x (la plage de x où le point de contact peut toucher le sol). Premier chiffre : sans limite sur l'angle du pied ; second : pied à moins de 35° de l'horizontale.

| Hauteur de hanche | Actuel | Nouveau |
| --- | --- | --- |
| 0.65 m | 0.22 m / 0.06 m | 0.25 m / 0.00 m |
| 0.70 m | 0.21 m / 0.13 m | 0.26 m / 0.01 m |
| 0.75 m | 0.30 m / 0.30 m | 0.28 m / 0.02 m |
| 0.80 m | 0.64 m / 0.64 m | 0.31 m / 0.31 m |

**Lecture :** peu de gain, et seulement si on accepte un pied très incliné. Sans limite d'angle, l'intervalle est un peu plus grand à 0.65–0.70 m (0.25–0.26 m contre 0.21–0.22 m). Avec un pied à moins de 35°, il tombe presque à zéro de 0.65 à 0.75 m, et à 0.80 m il est deux fois plus court (0.31 m contre 0.64 m). L'excursion de cheville tombe de 87° à 35° : le pied suit donc davantage la jambe (explication probable, non vérifiée séparément).

**Pas comparable 1 pour 1 à la thèse :** le workspace mesuré par leg2d (arc brut 1.48 m, 1.04 m traversable) vient d'un autre modèle et d'une autre méthode. L'ordre de grandeur est voisin du mien pour l'actuel (1.28 m et 0.99 m), pas plus.

## Forces en x et en z : plus de force verticale, mais un bout de pied presque singulier

Pour chaque pose d'appui, le Jacobien du point de contact donne la force que les deux moteurs peuvent produire (couples limités à 55 N·m en continu ou 144.5 N·m en crête, thèse Morand §3.1). Les valeurs ci-dessous sont des médianes sur la ligne d'appui à hauteur de hanche h, avec le contact au point le plus bas de la semelle. Fx > 0 = le sol pousse le robot vers l'avant. Les poses presque singulières (conditionnement du Jacobien supérieur à 30, où la force théorique est infinie dans une direction) sont exclues des médianes, pour les deux montages.

| h | Fz max continu (actuel / nouveau) | Fz max crête | Pire cas de Fz continu sur la ligne | Fx possible à Fz = 148 N, continu | Conditionnement médian du Jacobien |
| --- | --- | --- | --- | --- | --- |
| 0.70 m | 113 / 235 N | 296 / 618 N | 71 / 225 N | \[−85 ; −12\] / \[−46 ; +204\] N | 2.2 / 18.3 |
| 0.75 m | 111 / 189 N | 292 / 497 N | 29 / 169 N | \[−91 ; −34\] / \[−18 ; +151\] N | 3.0 / 18.6 |
| 0.80 m | 124 / 458 N | 325 / 1204 N | 33 / 56 N | \[−75 ; +18\] / \[−47 ; +83\] N | 6.0 / 11.6 |

**Ce que ça dit :**

- **Poids du corps :** sur une jambe il faut 148 N. L'actuel ne peut pas le tenir en continu sur la moitié de la ligne (médiane 111 à 124 N) ; le nouveau le tient presque partout (189 à 458 N en médiane).
- **Mais la même raison limite le mouvement vertical :** à la pose debout, avec l'appui tout au bout du pied, la hauteur de ce point ne change que de 0.044 et 0.018 m par radian de chaque moteur, contre 0.40 et 0.30 m/rad pour l'actuel. Avec 22 rad/s à vide, la vitesse verticale maximale du pied est d'environ 1.4 m/s au lieu de 15 m/s (bornes, moteurs en phase). À vérifier aux autres poses.
- **Propulsion :** à 148 N d'appui, la plage de Fx de l'actuel est surtout négative (freinage) ; celle du nouveau s'ouvre vers l'avant (jusqu'à +83 à +204 N).
- **Anisotropie bien pire à la pose debout :** conditionnement du Jacobien de 99 contre 2.9 au bout du pied (3.0 et 4.4 au talon et à mi-semelle, comme V1), et de 12 à 19 en médiane sur la ligne d'appui contre 2 à 6. Dans les deux montages, environ 22 % des poses valides sont presque singulières (conditionnement > 30).
- **Très sensible à A et B :** à la pose debout, le conditionnement va de 18 à 1140 quand A varie de ±6 mm en x et ±20 mm en z. Avec A nominal, il vaut 22 pour B à 10 cm (effort de tige 2.00 F), 99 à 13 cm (1.56 F), 21 à 16 cm (1.28 F) et 12 à 20 cm (1.04 F) : 13 cm tombe près d'une singularité, pas 16 ou 20 cm. Seule la pose debout a été testée ainsi.
- **Explication probable de la hausse de Fz :** non testée séparément ; elle est liée à la même quasi-singularité.

Effort de tige pour 1 N de force verticale, sur la même ligne d'appui (pied à moins de 35° de l'horizontale) :

| h | Actuel | Nouveau |
| --- | --- | --- |
| 0.70 m | −10.5 … −4.1 F (traction) | +1.10 … +1.25 F (compression) |
| 0.75 m | −8.4 … +3.7 F | +1.11 … +1.38 F |
| 0.80 m | −6.3 … +3.5 F | −0.59 … +1.57 F (négatif : appui au talon) |
| Pire cas, cône de frottement μ = 0.5 | 12.5 F en traction, 5.0 F en compression | 1.85 F en compression, 0.75 F en traction |

**Limites :** liens rigides et sans masse, couples moteurs constants (pas de courbe couple-vitesse), pas de frottement dans les articulations. Ce sont des capacités statiques, pas des performances en course.

## Flambage du tube carbone et charges de conception

*Chart: Tube Ø14/Ø12 : marge de flambage 2.6 à 4.5 à 3 poids du corps, 1.6 à 2.7 à 5 (calcul d'Euler · tube lu sur le mesh CAD, module E supposé · charges = hypothèses (1.55 F × poids du corps de 148.5 N))*

Le tube actuel mesure Ø14 mm extérieur et Ø12 mm intérieur d'après le mesh CAD `EXPORT_achilles_left-v7_1.stl` : c'est lu sur le CAD, pas mesuré sur la pièce réelle, mais cohérent avec les 40 g de la thèse. Pour la tige de 527 mm articulée aux deux bouts, la charge critique d'Euler est de **2.2 à 3.7 kN** avec un module E de 70 à 120 GPa (valeurs générales pour un tube carbone, à vérifier).

- **Debout sur une jambe :** 232 N, marge de 9.3 à 16.0.
- **3 poids du corps** (hypothèse de charge pour un saut ou une course) : 695 N, marge 3.1 à 5.3 ; avec frottement 824 N, marge 2.6 à 4.5.
- **5 poids du corps avec frottement :** 1.37 kN, marge 1.6 à 2.7, à renforcer (tube plus gros ou plus épais) si on vise ce niveau.

Les valeurs en poids du corps sont mes hypothèses, pas des mesures : les efforts crête réels sont à relever dans une simulation dynamique ou sur banc. Le flambage n'est pas la seule limite : le lug imprimé, la goupille et l'appui sur le fémur doivent aussi tenir ces efforts. Leur matière et leur géométrie ne sont pas documentées (NOT DOCUMENTED), je ne les ai donc pas calculés.

## Interférences 3D : le tibia et la cuisse sont libres, la pushrod est frôlée

J'ai mesuré, sur les maillages CAD de l'export, la distance entre l'axe de la tige (cylindre Ø14 mm, dans le même plan y que l'actuelle) et les autres pièces de la jambe. Une valeur négative veut dire que la tige toucherait la pièce. Distances en mm, surface de la tige à la surface de la pièce.

| Pose | Tibia (actuel / nouveau) | Pushrod | Cuisse | Pied |
| --- | --- | --- | --- | --- |
| Debout (q = 0) | 9.4 / 5.2 | 61 / **0.7** | 14.8 / 7.3 | 2.3 / 3.5 |
| Genou plié au maximum (cam −0.48 rad, cuisse −0.21 rad) | 9.5 / 5.0 | 56 / **0.5** | 7.7 / 31.4 | 21.5 / **−0.9** |
| Autres poses testées | 5.3 à 5.6 / 2.0 à 5.2 | 56 / 0.7 à 2.5 | 14.8 / 0.8 à 15.2 | −4.2 / 3.2 à 3.5 |

**Ce qu'il faut retenir :**

- **Pushrod :** la tige passe à 0.5–0.8 mm de la pushrod dans presque toutes les poses d'appui. C'est le point dur : sur le schéma de la section 2, la tige longe l'extrémité de la pushrod côté genou.
- **Tibia :** au moins 2.0 mm partout, 5.2 mm debout (l'actuelle garde au moins 5.3 mm). Plus de problème.
- **Cuisse :** au moins 0.8 mm, 7.3 mm debout (je n'ai pas compté les 45 premiers mm autour du pivot, où la tige est dedans par construction).
- **Pied :** −0.9 mm quand le genou est très plié ; l'ancienne tige, qui fonctionne sur le robot, affiche déjà −4.2 mm dans ce test. Il faut donc lire les écarts entre montages, pas les valeurs absolues, à ±5 mm près.

**Pistes :** décaler la tige d'au moins 3 à 5 mm en y, du côté qui libère la pushrod sans reprendre le tibia, puis revérifier le pied en flexion maximale. Mon test ne voit ni les têtes de vis ni les lugs détaillés ni les tolérances : à confirmer sur le CAD complet.

## Bilan : est-ce que ça vaut la peine ?

**Oui pour la robustesse du lug, non pour la performance.** Les six premiers critères sont ceux que j'avais proposés dans le plan, avant de calculer ; le septième, sur le conditionnement du Jacobien, est apparu avec les résultats.

| Critère | Résultat | Verdict |
| --- | --- | --- |
| Effort de tige crête réduit d'au moins 30 % | −73 % debout (427 → 116 N) ; 3.5 à 9 fois plus faible sur la plage d'appui | Atteint |
| Marge de flambage ≥ 2 au pic | 2.6 à 4.5 à 3 poids du corps ; 1.6 à 2.7 à 5 poids du corps | Atteint jusqu'à 3 poids du corps |
| Perte de workspace traversable < 10 % | étendue x −14 %, aire −16 %, arc −5 % | Non atteint (x et aire) |
| Loi du pied acceptable | excursion de cheville 35° contre 87° ; pied à plus de 35° pour toucher le sol de 0.65 à 0.75 m | À trancher en dynamique |
| Aucune interférence | pushrod 0.5 à 0.8 mm ; pied −0.9 mm genou plié ; tibia et cuisse libres | Non atteint (pushrod) |
| Pas de retour en traction | 0.59 F au talon (0.75 F avec frottement) | Partiel : à dimensionner |
| Jacobien bien conditionné à la pose debout | 99 contre 2.9 au bout du pied seulement (3.0 et 4.4 au talon et à mi-semelle) ; vitesse verticale max de ce point ≈ 1.4 m/s contre 15 m/s | Partiel : bout du pied seulement |

### Plan d'action recommandé

1. **Caler la géométrie dans le CAD :** hauteur de A (61 mm au-dessus du genou), position et plan y de B. Le conditionnement debout passe de 18 à 1140 selon A : ce point décide de tout.
2. **Tester B plus loin devant la cheville** (16 à 20 cm) : l'effort baisse (1.28 à 1.04 F) et le conditionnement debout tombe à 21–12. Re-balayer tout le workspace avant de conclure.
3. **Simuler la dynamique** avec `model_new.xml` (rig leg2d ou équivalent) pour obtenir les efforts crête réels dans la tige et la vitesse verticale réellement accessible.
4. **Choisir la section du tube :** Ø14/Ø12 suffit jusqu'à 3 poids du corps ; au-delà il faut plus gros ou plus épais.
5. **Résoudre l'interférence avec la pushrod :** décalage en y d'au moins 3 à 5 mm.
6. **Dimensionner lug, goupille et appui fémur** en compression, plus une traction résiduelle d'environ 0.75 F si le talon touche.
7. **Banc de charge** avec cellule de force sur la tige, avant tout test en marche libre ; harnais ou rig obligatoire pour les premiers essais.

## Limites, questions ouvertes et fichiers

**Rien de ce document n'a été testé sur le robot.** Voici ce qui est conçu, construit et validé :

| Statut | Contenu |
| --- | --- |
| Conçu (modèle) | tous les chiffres : statique, workspace, forces, flambage, interférences |
| Construit | rien de la nouvelle architecture ; l'ancienne est le robot actuel |
| Testé et validé | seulement des contrôles internes : deux méthodes de calcul qui concordent, Jacobiens contre différences finies, 5.75 F contre le 5.5 F de ton schéma |

### Hypothèses à valider

1. **Hauteur de A :** 61 mm au-dessus du genou, lue sur le CAD ; le côté (26 mm derrière l'axe) est confirmé par toi. La sensibilité du conditionnement à A est forte (18 à 1140 pour ±6 mm en x et ±20 mm en z).
2. **Position de B :** hauteur z = −24.5 mm (celle de l'ancien pivot du talon) et même plan y que l'ancienne tige (décalage latéral de −22.5 mm). Si B était au centre du pied (y = 0), la tige serait désaxe d'environ 2° hors du plan : non étudié.
3. **Centre de pression debout :** il dépend de l'équilibre du corps entier, dont la répartition de masse n'est pas documentée (NOT DOCUMENTED). D'où le balayage de la section « Le piège » plutôt qu'une valeur unique.
4. **Limites articulaires :** reprises de l'export CAD ; la cam est supposée libre sur ±π.
5. **Modèle :** liens rigides, sans masse ni frottement, couples moteurs constants, pas de dynamique.
6. **Masses :** les masses du XML CAD (environ 5.4 kg au total) sont fausses ; j'ai utilisé les 15.14 kg pesés de la thèse.
7. **Tube :** dimensions lues sur le CAD, module E supposé.

### Questions ouvertes

- **Cheville : verrouillée ou fermée par la tige ?** Le CAD ferme la cheville par la tige (angle de −67° à +20° dans mon calcul). [`walk_mit/env.py`](https://github.com/nathmo/running_robot/blob/f4d2cae/walk_mit/env.py) (mode « rigid ») semble la verrouiller par des égalités `lock_ankle_L/R` à angle constant ; je n'ai pas lu `make_ankle_variants`. Les résultats leg2d (arc brut 1.48 m, traversable 1.04 m, anisotropie 19:1) viennent de ce second modèle, donc pas comparables 1 pour 1 à mes chiffres. Lequel est le robot réel ?
- **Rupture du lug actuel :** quelle force ou quel couple l'a cassé, et dans quelle phase ? Cela permettrait de vérifier mon effort de 427 N dans le cas réel.
- **Contact au sol :** pied pointe seule ou semelle ? Cela décide si la traction résiduelle au talon compte.

### Fichiers et reproductibilité

`legkin.py` (cinématique et statique) et `workspace.py` sont publiés dans [`code/`](code/), et les quatre figures dans [`figures/`](figures/). Le modèle `model_current.xml` est [`EXPORT_assembly-v36_closed.xml`](https://github.com/Dash-organisation/dash-cad/blob/main/models/v2-standing-f36/EXPORT_assembly-v36_closed.xml) ; `workspace.py` recalcule `model_new.xml` à partir de ce fichier. Pour relancer : `pip install -r requirements.txt`, puis `python3 workspace.py 0.01`. Les scripts `analyze.py`, `final_numbers.py`, `clearance3d.py` et `figures_ws.py` et les résultats intermédiaires ne sont pas publiés.

### Sources

- Thèse Morand, §3.1 et tableau 3.1 : masses pesées, couples moteurs, cheville bloquée par un tube carbone de 40 g.
- [`EXPORT_assembly-v36_closed.xml`](https://github.com/Dash-organisation/dash-cad/blob/main/models/v2-standing-f36/EXPORT_assembly-v36_closed.xml) : géométrie et limites articulaires.
- `RunningRobot/meshes/FemurLeft.stl` (ancienne CAO, archive [`legacy-cad`](https://github.com/Dash-organisation/dash-cad/blob/main/archive/legacy-cad/README.md)) et `EXPORT_achilles_left-v7_1.stl` : trou A et section du tube.
- [`leg2d/README.md`](https://github.com/nathmo/running_robot/blob/f4d2cae/leg2d/README.md) (workspace mesuré) et [`walk_mit/env.py`](https://github.com/nathmo/running_robot/blob/f4d2cae/walk_mit/env.py) (cheville « rigid ») : `nathmo/running_robot`.
