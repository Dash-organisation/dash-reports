> **Status (added 2026-12-18):** proposal for a next robot; no decision was taken. The simulation duel that it proposes was not run.
> **Date of the study:** 2026-12-04. **Language:** French.
> **Where things are now:** The September study is in [`REPORT.md`](REPORT.md). The code cited is in `nathmo/running_robot`, at commit `f4d2cae`. The "Live project state" block mentioned at the end was in the Claude project (not published).

# DASH-02 — Transmission du genou : cam (4-bar) vs belt

Dec 4, 2026 · @TK

## Verdict

**Pour DASH-02, je partirais sur un genou à belt (ratio 1,0–1,3), mais seulement après un duel en simulation contre un 4-bar ré-optimisé, et à condition de refaire la cuisse en structure métal/CFRP.** Le problème de DASH-01 n'est pas « cam vs belt » en soi. C'est le ratio du 4-bar actuel, qui varie de 0,27 à 8,4 selon la pose et vaut 0,47 en stance : le genou reçoit moins de la moitié du couple moteur là où le robot est limité en couple.

- **Belt :** ratio constant, pas de singularité, range of motion complet du genou. En échange : preload permanent de 1,5–3 kN sur les axes, risque de ratcheting, une poulie au genou (masse distale) et un encodeur absolu au genou obligatoire.
- **Cam (4-bar) :** rigide, sans preload, léger (137 g par jambe), et c'est ce qu'utilisent les humanoïdes rapides industriels (Unitree H1, Atlas électrique, Cassie). Mais le ratio dépend de la pose, avec des singularités, et un seul 4-bar couvre mal un grand débattement de genou.
- **Ce qui tranche :** un sweep en simulation (rail\_bound + leg2d) d'un plant « belt » contre un plant « 4-bar optimisé », avec les vitesses moteur limitées. Environ 2–4 jours de travail, avant toute CAO.

Tout ce qui concerne la belt sur DASH est **designé sur papier uniquement** : rien n'a été construit ni testé.

## Ce que fait la cam aujourd'hui (DASH-01, mesuré ou calculé)

Sur DASH-01, la « cam » est la manivelle de 120 mm du moteur cam, qui pousse le genou via un pushrod : c'est un 4-bar parallèle, pas une came à profil. Aebi l'a choisi pour sa rigidité et sa simplicité (pas de prétension), en acceptant les singularités et un range of motion réduit (Aebi §3.3).

| Grandeur | Valeur | Statut | Source |
| --- | --- | --- | --- |
| Ratio N = dφ\_cam/dψ\_genou en stance | 0,47 → genou ≈ 68 N·m sur 144,5 N·m moteur | calculé sur le plant | [`calc/fourbar.py`](calc/fourbar.py) |
| Ratio sur la grille de poses (P5–P95) | 0,27–8,4 (médiane 0,80) | calculé | idem |
| Vitesse genou en stance | ≈ 46 rad/s (2,1× le moteur) | calculé | knee-belt REPORT §2 |
| Bande (cam, thigh) sûre | 11,0 % (G) / 9,4 % (D) de sa bounding box | mesuré | Morand §3.4.1 |
| Anisotropie de force au pied (vertical : fore-aft) | ≈ 19:1 en stance | mesuré/modèle | Morand §6.2.2 |
| Workspace traversable | 1,04 m sur 1,48 m d'arc brut ; les 0,42 m avant sont du « fold territory » | simulé | [`leg2d/README.md`](https://github.com/nathmo/running_robot/blob/f4d2cae/leg2d/README.md), rail\_bound |
| Mode de défaut dominant sur rig leg2d | collapse 196/384 points, attribué *plausiblement* au snap-through du genou | simulé | [`leg2d/README.md`](https://github.com/nathmo/running_robot/blob/f4d2cae/leg2d/README.md) |
| Coût de la saturation de couple sur la vitesse | 14,5 → 7,4 m/s (−49 %), puis 6,55 m/s avec le délai MIT de 7 ms | simulé | rail\_bound |
| Masse mobile du 4-bar | 66 g (cam) + 71 g (pushrod) par jambe | CAD/plant | [`dash01.xml`](https://github.com/nathmo/running_robot/blob/f4d2cae/walk_mit/model/dash01.xml) |

Trois choses comptent pour le choix. Le robot est **limité en couple, pas en vitesse** : la saturation coûte 49 % de vitesse, la tension du bus ne change rien (Morand §6.2.5). Or le 4-bar divise le couple genou par \~2 en stance. Enfin, l'attribution du collapse au snap-through du 4-bar est une hypothèse du README, pas une preuve : le test du §7 la vérifie.

## Ce qu'on avait conclu en septembre (étude knee-belt)

L'étude du 25.09.2026 ([DASH-01 Belt Knee](2026-09-25_knee-belt_feasibility.html), source dans [`REPORT.md`](REPORT.md)) concluait : **belt utilisable, sous cinq conditions**. Tout reste valable ; je n'ai rien trouvé qui le contredise.

- **Dimensionnement au couple de stall mesuré**, 144,5 N·m : Gates Poly Chain GT Carbon 8MGT, 21 mm, poulies 40 dents (PD 101,9 mm), 1:1. Effort tangentiel 2,84 kN, soit 64 % du rating catalogue (valeur à 88 rpm, continuous duty).
- **Preload structurel permanent** : 0,7–1,5 kN par brin, soit 1,5–3 kN radial sur les axes au repos. Les pièces imprimées et les paliers iglidur ne tiennent pas ça.
- **Tendeur fixe (vis/excentrique), jamais à ressort** : le couple s'inverse à chaque pas.
- **Encodeur absolu au genou** : un saut de dent décale le zéro sans que l'encodeur moteur le voie.
- **Butée souple côté genou** : un arrêt rigide à 20 rad/s en 5 ms ajoute ≈ 86 N·m dans la belt.

Trois points de l'étude pèsent plus lourd maintenant qu'on parle d'un redesign :

1. **La belt ne réduit presque pas l'inertie de jambe**, car les deux moteurs sagittaux sont déjà sur le corps. Elle sert le workspace et le ratio constant, pas la masse.
2. **Raideur estimée 6,7–20·10³ N·m/rad**, mode du tibia ≈ 39–68 Hz. C'est une borne haute (incertitude ≈ 2×) : la déflexion des dents n'est pas comptée, et le module de la Poly Chain Carbon n'est **pas documenté**.
3. **À 1:1 le genou plafonne à 22 rad/s** contre ≈ 46 rad/s avec le 4-bar en stance. Le ratio doit donc être balayé en simulation, pas fixé à 1.

## Ce que font les autres robots

**Les humanoïdes industriels rapides placent les moteurs près de la hanche et descendent au genou par linkage (ou par vis) ; les belts se trouvent surtout sur les plateformes de recherche QDD à ratio fixe.** Les deux robots les plus rapides du moment (Unitree Superman, MirrorMe Bolt) ne publient rien sur leur transmission de genou.

**Ce que donne humanoid.guide.** J'ai extrait les 360 fiches humanoïdes du site (API du catalogue, 04.12.2026). Le champ « Gear tech » décrit le **réducteur** (harmonic, planetary, cycloidal), pas la topologie qui amène le couple au genou : 191 fiches sur 360 ne le renseignent pas, une seule mentionne une belt (servo hobby), 9 un câble/tendon (surtout bras et mains). Le champ « Platform » n'est rempli que pour 11 robots, donc le filtre bipedal/wheeled du lien ne trie presque rien. Le site est utile pour situer masse et vitesse, pas pour trancher cam vs belt. Son article de synthèse [Belts, Cables and Linkages](https://humanoid.guide/?p=19756) est en revanche directement pertinent.

| Robot | Masse | Vitesse max | Transmission vers le genou | Chiffres publiés | Source |
| --- | --- | --- | --- | --- | --- |
| [Unitree Superman](https://humanoid.guide/product/superman/) | 45 kg | 12,66 m/s (annonce, non vérifiée) | non publiée ; QDD planetary | jambe 0,85 m | humanoid.guide |
| [MirrorMe Bolt](https://humanoid.guide/product/bolt/) | 75 kg | 10 m/s sur tapis, harnais | non publiée | 20 DOF | [MDPI 2026](https://www.mdpi.com/2313-7673/11/11/811) |
| [Unitree H1](https://unitree.com/mobile/h1) | ≈ 47 kg | — | linkage depuis moteurs près de la hanche | genou ≈ 360 N·m ; cuisse/tibia 400 mm | Unitree ; [humanoid.guide](https://humanoid.guide/?p=19756) |
| Atlas électrique | — | — | linkage depuis moteurs près de la hanche | ratio non publié | [humanoid.guide](https://humanoid.guide/?p=19756) |
| [Cassie](https://arxiv.org/pdf/2010.09047) | 31 kg | 4,5 m/s | moteur genou à la hanche, 4-bar avec leaf springs | réducteurs cycloïdaux | arXiv 2010.09047 ; Aebi §2.2.2 |
| [MIT Humanoid](https://arxiv.org/pdf/2104.09025) | ≈ 21 kg | — | belt dans genou et cheville | genou : ratio 12, 136 N·m, 22,5 rad/s | arXiv 2104.09025 |
| [HECTOR](https://arxiv.org/pdf/2312.11868) | 16 kg | — | belt 1,55:1 après planetary 9,1:1 | 33,5 → 51,9 N·m ; 21,0 → 13,6 rad/s | arXiv 2312.11868 |
| Mini Cheetah (quadrupède) | — | — | belt 5MGT 9 mm, 18:28, tendeurs à vis | « pas de skip » rapporté | Katz 2019 (blog), via étude knee-belt |
| [Capler-Leg](https://humanoid.guide/?p=19756) (ETH) | jambe 4,0 kg | — | câble Dyneema DM20, étage 1,33 | ≈ 2° d'allongement au couple max ; ≈ 500 000 cycles | humanoid.guide |
| [BHR8-J1](https://humanoid.guide/?p=19756) | 45 kg | — | vis à billes + linkage à ratio variable | 318 N·m genou | humanoid.guide |
| [Leg DFKI](https://arxiv.org/pdf/2610.16604) (Kumar 2026) | jambe 6,1 kg | — | double 4-bar au genou ; belt 1,6:1 pour la cheville | ratio genou 2,41 (tendu) → 0,49 (plié) | arXiv 2610.16604 |

Deux leçons pour DASH. D'abord, un linkage peut être **conçu** pour avoir un ratio élevé là où il faut du couple : BHR8-J1 et le leg DFKI le font exprès, alors que le 4-bar de DASH-01 a son pire ratio en stance. Ensuite, les belts réussies (MIT, HECTOR, Mini Cheetah) sont toutes en aval d'un actionneur QDD. La plus proche de DASH est celle du MIT Humanoid : 136 N·m au genou, avec un étage belt d'environ 2:1 déduit des ratios (non confirmé par le papier). Aucune des sources lues ne documente le ratcheting ou la raideur de ces belts en course rapide.

## Cam (4-bar) vs belt, critère par critère

**La belt gagne sur le ratio, le workspace, le modèle et l'estimation d'effort ; le 4-bar gagne sur la structure, la masse distale, la robustesse aux chocs et l'effort de fabrication.** Les lignes en gras sont celles qui pèsent le plus pour un robot de vitesse limité en couple.

| Critère | Cam (4-bar) | Belt | Avantage |
| --- | --- | --- | --- |
| **Ratio genou/moteur** | dépend de la pose : 0,47 en stance, 0,27–8,4 sur la grille ; peut être ré-optimisé mais reste variable | constant, choisi par les poulies (0,75–1,55 envisageable) | belt |
| **Workspace / range of motion** | limité par les singularités et l'angle de transmission ; 1,04 m traversable sur 1,48 m | pas de singularité ; ROM limité seulement par les butées | belt |
| **Snap-through / collapse** | mode de défaut plausible (196/384 points sur leg2d) | impossible géométriquement ; remplacé par le saut de dent | belt, si pas de ratcheting |
| **Structure et paliers** | aucun preload ; paliers lisses iglidur acceptables | 1,5–3 kN radial permanent : cuisse métal/CFRP, roulements, alignement | 4-bar |
| **Masse distale** | 137 g mobiles par jambe (cam + pushrod) | belt ≈ 0,10 kg + poulie au genou (estimation 0,15–0,5 kg, non dessinée) | 4-bar |
| Raideur | bielle en traction/compression, très raide (non mesurée) | 6,7–20·10³ N·m/rad estimé, borne haute ; mode tibia 39–68 Hz | 4-bar |
| Jeu (backlash) | jeu des paliers lisses ; usure inégale par oscillation (Aebi §3.3) | quasi nul si tendue ; erreur de transmission de la denture | égal |
| **Choc, chute** | la bielle peut flamber ou casser une rotule | saute une dent : protège le moteur mais décale le zéro | dépend du capteur |
| Capteur nécessaire | encodeur moteur suffit si modèle de loop exact | encodeur absolu au genou obligatoire | 4-bar |
| Estimation d'effort au pied depuis le courant | dégradée près des singularités (Aebi §3.5) | jacobien constant côté genou, plus propre | belt |
| Modèle / simulation | loop fermé (`<connect>` MJCF), bande (cam, thigh) non rectangulaire, limites 2D | couplage linéaire q\_genou = φ\_moteur − θ\_thigh ; limites indépendantes | belt |
| Maintenance | changer les paliers lisses | tension à recontrôler, poussière dans la denture, carter | 4-bar |
| Fabrication, coût | pièces simples, imprimables | poulies alu, belt Gates, tendeur, cuisse usinée ; coût non chiffré | 4-bar |
| Ce que font les robots rapides | H1, Atlas, Cassie : linkages | MIT Humanoid, HECTOR : belts, à couple plus faible | aucun signal clair |

Ce tableau est qualitatif : aucune ligne n'a été testée sur DASH côté belt. Les deux lignes qui décideraient vraiment (ratcheting à 144,5 N·m, gain de vitesse avec ratio constant) sont empiriques.

## Options pour DASH-02

**Mon choix : B (belt), validé contre A (4-bar ré-optimisé) dans le même outil de simulation avant de dessiner quoi que ce soit.** C et D sont plus ambitieux et ne se justifient que si B et A échouent tous les deux.

| Option | Principe | Pourquoi pour DASH | Coût (temps, argent, risque) | Ce que ça casse en aval | Test le moins cher |
| --- | --- | --- | --- | --- | --- |
| **A — 4-bar ré-optimisé** (prudent) | mêmes moteurs et même topologie ; on déplace les points d'attache et les longueurs pour mettre les singularités hors du workspace de course et viser N ≈ 1–1,5 en stance | priorité n°1 de Morand (§6.2.2, §7.3) ; pas de preload, pièces imprimables ; Aebi prévoyait déjà d'ajuster les longueurs (Fig. 3.2) | faible : CAO + sim, quelques semaines ; risque faible | presque rien : même structure MJCF, re-calibration du workspace | sweep paramétrique du 4-bar dans `fourbar.py` + rail\_bound |
| **B — Belt, moteur genou sur le corps** (recommandé) | belt 8MGT 21–36 mm du moteur genou (coaxial à la hanche) jusqu'au genou ; ratio 1,0–1,3 | supprime singularités et snap-through ; double le couple genou en stance ; workspace complet ; modèle linéaire plus simple pour le RL | moyen-élevé : cuisse métal/CFRP, roulements, tendeur, encodeur genou ; risque : ratcheting, preload | MJCF (loop → couplage), joint map, safety layer (limites deviennent rectangulaires), calibration, largeur de hanche | plant « belt » dans rail\_bound/leg2d, puis banc de ratcheting |
| **C — Câble/capstan Dyneema** (ambitieux) | câble synthétique enroulé sur tambours, comme Capler-Leg (ETH) | pas de dents à sauter, zéro backlash, plus léger qu'une belt | élevé : terminaisons, fluage, sensibilité à la chaleur, ≈ 2° d'allongement au couple max ; peu d'expertise dans l'équipe | comme B, plus un modèle de compliance | prototype de capstan sur le banc de B |
| **D — Double 4-bar à ratio conçu** (ambitieux) | linkage à deux boucles dont le ratio est fort jambe tendue (poussée) et faible jambe pliée (vitesse), comme le leg DFKI (2,41 → 0,49) | garde la rigidité du linkage et exploite la non-linéarité au lieu de la subir | élevé : synthèse cinématique, plus de rotules ; modèle plus complexe | MJCF avec deux loops ; workspace 2D encore plus contraint | synthèse en sim, même banc que A |

Les vis à billes ou à rouleaux (BHR8-J1, Optimus, Kangaroo) sont écartées : elles demandent des actionneurs linéaires, donc d'abandonner les AKE90-8.

**Pourquoi B plutôt que A.** DASH est limité en couple (−49 % de vitesse par saturation), et le gain le plus direct est d'amener 100 % du couple moteur au genou en stance. Un 4-bar peut s'en approcher en stance, mais un seul 4-bar garde un angle de transmission qui se dégrade aux extrémités d'un grand débattement (connaissance générale, à vérifier dans le sweep A). La belt donne aussi un modèle plus simple, ce qui compte pour le sim2real du RL.

**Ce qui ferait basculer vers A.** Si le sweep montre qu'un 4-bar ré-optimisé atteint ≥ 90 % de la vitesse de B, A gagne : même performance sans preload, sans encodeur supplémentaire, sans cuisse métal. Idem si le banc montre un ratcheting sous 144,5 N·m avec une belt de 36 mm.

**Choix du ratio pour B.** Le ratio échange couple contre vitesse au genou ; la belt n'ajoute pas de puissance. À 1:1 le genou atteint le couple normalisé d'un Unitree H1, au prix d'une vitesse à vide de 22 rad/s au lieu de ≈ 46 rad/s aujourd'hui en stance.

*Chart: À 1:1, la belt donne au genou le couple normalisé d’un Unitree H1 (Calcul : pic AKE90-8 144,5 N·m et 22 rad/s (Morand Tab. 3.1), m = 15,14 kg, L hanche→pied ≈ 0,94 m (plant) ; ratio 4-bar 0,47 (calc/fourbar.py) ; H1 : 360 N·m, 47 kg, L = 0,8 m (Unitree))*

La normalisation τ/(m·g·L) est grossière (L pris comme longueur hanche→pied), mais elle situe DASH : aujourd'hui son genou a la moitié de l'autorité d'un H1 en stance. Un ratio 1,0–1,3 la ramène à ce niveau ; au-delà, on perd trop de vitesse genou pour une course.

## Plan d'expériences pour trancher

**Deux étapes de simulation, puis deux bancs, avant toute pièce de robot.** Les seuils pass/fail ci-dessous sont des propositions à discuter avec le superviseur, pas des valeurs issues des thèses.

1. **Tester l'hypothèse snap-through (½ jour).** Relancer le sweep leg2d (384 points) avec un genou idéal à ratio constant 1:1, sans loop. Si les collapses chutent fortement sous 196, le 4-bar est bien en cause ; sinon le problème est ailleurs (contrôle, cadence) et la belt ne le résoudra pas.
2. **Duel A vs B en simulation (2–4 jours).** Variante `dash02_belt.xml` : remplacer le `<connect>` par un couplage fixe + ressort série (k balayé de 5·10³ à 2·10⁴ N·m/rad), ratio balayé de 0,75 à 1,55, vitesses moteur limitées à 22 rad/s. Pour A, sweep paramétrique des longueurs du 4-bar dans `fourbar.py`. Mesurer pour chaque candidat : vitesse rail\_bound avec le délai de 7 ms, workspace traversable, collapses leg2d, anisotropie en stance.
   - Pass proposé pour B : rail\_bound ≥ 7,5 m/s (+15 % vs 6,55), workspace traversable ≥ 1,3 m, collapses < 50/384.
   - A gagne si sa vitesse rail\_bound atteint ≥ 90 % de celle de B.
3. **Banc de ratcheting (≈ 1 semaine + pièces).** Un AKE90-8, une belt 8MGT-21, deux poulies 40 dents, poulie genou bloquée, encodeur externe côté genou. Rampe de couple jusqu'à 144,5 N·m à trois prétensions.
   - Pass proposé : aucun saut de dent jusqu'à 180 N·m (1,25 × le pic) à une prétension dont la charge d'axe reste dans ce que la structure peut porter.
   - Mesurer aussi la boucle d'hystérésis ±144,5 N·m : elle donne la raideur et le jeu, aujourd'hui **non documentés**.
4. **Drop test d'une jambe sur le rig (≈ 10³ impacts).** Encodeur genou actif, butée souple côté genou. Pass proposé : zéro saut de dent, dérive du zéro < 0,5°.
5. **Robot complet, sous harnais uniquement.** E-stop web, limites de courant et de couple dans le safety layer, butées logicielles avant les butées souples, black-box à 200 Hz.

Si l'étape 1 ou 2 donne raison à A, les étapes 3 et 4 tombent et le redesign reste un 4-bar.

## Questions ouvertes

- Masse réelle d'une poulie 40 dents allégée au genou : non dessinée ; l'estimation 0,15–0,5 kg coûterait 0,14–0,47 m/s de plafond si l'on applique la sensibilité de ≈ 0,93 m/s par kg de masse distale ([`walk_mit/config.py`](https://github.com/nathmo/running_robot/blob/f4d2cae/walk_mit/config.py)). C'est une borne haute, car le genou est moins distal que le pied.
- Longueur axiale de l'AKE90-8 et largeur de hanche avec deux moteurs coaxiaux : **non documentées** dans le repo (plan CubeMars). Le hip roll sature déjà à 100 % du pic dans le budget RL.
- Module et raideur de denture de la Gates Poly Chain GT Carbon : **non documentés** (Gates Product Application, ou étape 3).
- Vitesse genou réellement demandée par une course à 6 m/s : à mesurer dans la sim avec limites de vitesse, avant de fixer le ratio.
- Transmission de genou de Superman et Bolt : non publiée ; à surveiller (papiers MirrorMe, teardowns).
- Le bloc « Live project state » indique comme tâche en cours le pied-lame : à mettre à jour si le redesign du genou devient la priorité.

## Sources

- Morand 2026, thèse DASH-01 : §3.4.1, §6.2.2–6.2.5, §7.3.
- Aebi 2026, thèse : §2.2.2, §3.3 (Fig. 3.2), §3.5, §5.4.
- Repo : [`leg2d/README.md`](https://github.com/nathmo/running_robot/blob/f4d2cae/leg2d/README.md) (leg2d, rail\_bound), [`dash01.xml`](https://github.com/nathmo/running_robot/blob/f4d2cae/walk_mit/model/dash01.xml), [`walk_mit/config.py`](https://github.com/nathmo/running_robot/blob/f4d2cae/walk_mit/config.py).
- Étude septembre : [`REPORT.md`](REPORT.md) et `calc/*.py` ; [DASH-01 Belt Knee](2026-09-25_knee-belt_feasibility.html).
- humanoid.guide : [catalogue filtré](https://humanoid.guide/?_include_obsolete=no&_platform=wheeled%2Cbipedal&_sort_feature=1) (360 fiches extraites le 04.12.2026), [Belts, Cables and Linkages](https://humanoid.guide/?p=19756), [Superman](https://humanoid.guide/product/superman/), [Bolt](https://humanoid.guide/product/bolt/).
- [Unitree H1](https://unitree.com/mobile/h1) ; [MIT Humanoid, arXiv 2104.09025](https://arxiv.org/pdf/2104.09025) ; [HECTOR, arXiv 2312.11868](https://arxiv.org/pdf/2312.11868) ; [Cassie, arXiv 2010.09047](https://arxiv.org/pdf/2010.09047) ; [Kumar et al., arXiv 2610.16604](https://arxiv.org/pdf/2610.16604) ; [BOLT running, MDPI Biomimetics 2026](https://www.mdpi.com/2313-7673/11/11/811).
