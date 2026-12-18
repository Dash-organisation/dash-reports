> **Status (added 2026-12-18):** state of the art of 21 to 22 September, made after the decision of 14 September and without reopening it. No blade foot was designed or built. The prices and the addresses were read in September 2026.
> **Date of the study:** 2026-09-21 to 2026-09-22. **Language:** French.
> **Where things are now:** The cited documents belong to third parties and are not published: the names `sources/…` are listed with their addresses in [`SOURCES.md`](SOURCES.md). The working files `CONTRADICTIONS.md`, `OPEN_QUESTIONS.md`, `factcheck.md` and the briefs are not published.

# État de l'art — lames élastiques en bout de pied

Rapport de synthèse, écrit par l'orchestrateur en session principale (vague D), à partir des
117 entrées vérifiées des cinq catalogues (`catalog/products.md`, `catalog/paralympic.md`,
`catalog/robots.md`, `catalog/modeling.md`, `catalog/fabrication.md`), des 26 corrections de
`factcheck.md` déjà appliquées, et de `CONTRADICTIONS.md`/`OPEN_QUESTIONS.md`. Toute affirmation
cite son ID d'entrée ; `E-XXX-NNN` renvoie à un catalogue de cette campagne, `C-XXX-NNN` à la
campagne close `research/blade/`.

**Page interactive** : la version web de ce rapport (tableaux filtrables, graphiques) n'est pas
publiée. Le contenu de référence est ce fichier et `catalog/*.md`.

**Ce que ce document n'est pas.** Il ne rouvre pas le `NO-GO` de [`../DECISION.md`](../DECISION.md) —
cette question (« faut-il engager un semestre sur une lame pour DASH-01 ») a sa propre campagne,
close le 2026-09-14, et n'est pas traitée ici. Ce document répond à une question différente et
plus large : qu'est-ce qui existe dans le monde, et si vous décidez d'aller plus loin, dans
quelle direction.

---

## 1. Ce qu'est une lame, et à quoi elle sert

Une lame de course est un élément structurel élancé et élastique, placé en aval de la cheville
(ou en tenant lieu), qui stocke de l'énergie de déformation pendant la phase de charge de
l'appui et en restitue une partie pendant le décollage. Trois points établis par cette campagne
en cadrent la physique.

**Une lame ne produit aucun travail positif net.** Un élément passif restitue au mieux ce qu'il
a stocké, moins l'hystérésis. Mesuré directement sur 55 prothèses réelles : hystérésis 4.28 %
(lames en J) à 5.14 % (lames en C), et retirer la semelle caoutchouc la réduit de 42 %
(`E-PAR-008`). Pour comparaison, un talon biologique restitue l'équivalent de 241 % de l'énergie
stockée à 2.8 m/s — génération active de puissance musculaire, pas seulement restitution passive
— contre 63–95 % pour une lame passive (`E-PAR-008`, chiffres de littérature cités par les
auteurs). Une lame ne remplace pas un moteur.

**La raideur d'une lame n'est pas une grandeur unique.** Elle dépend du protocole de mesure
autant que de l'objet mesuré. Cinq protocoles normalisés (AOPA, ISO 10328, ISO 22675, ISO 16955,
AGLD) appliqués aux mêmes pieds donnent des écarts allant jusqu'à 24 % sur la quasi-raideur et
161 % sur le facteur de puissance de cheville (`E-MOD-011`). Sur le même modèle Össur Cheetah,
deux protocoles donnent 34.2 kN/m (angle neutre, Brüggemann 2008) contre 29.2 kN/m (angle de
course réel, Beck et al. 2016) — un écart de 10 à 39 % selon l'angle testé (`E-PAR-008`,
`CONTRADICTIONS.md` X-PAR-002). Tout chiffre de raideur cité dans ce rapport porte son protocole.

**Le point de contact se déplace pendant l'appui, et cet effet est double.** Un effet
géométrique — le bras de levier entre l'ankle et le point de charge migre, d'un facteur pouvant
aller jusqu'à ~9× entre les bornes observées (`E-MOD-016`, `E-MOD-001`) — et un effet
rhéologique indépendant : une mesure *in situ* en course réelle donne une raideur apparente
d'environ 26 kN/m contre une raideur mesurée au banc statique inférieure d'environ 5 kN/m sur le
même type de lame, écart attribué au taux de charge (`E-MOD-016`, confiance moyenne — source
non lue en primaire). Une lame caractérisée au banc statique ne se comporte pas comme en course.

---

## 2. Le paysage produit — ce qui s'achète, et pour qui

28 entrées relevées (`catalog/products.md`). Aucun filtre de budget ou d'échelle n'a été
appliqué pendant la collecte ; le tableau ci-dessous les classe toutes, y compris celles hors
plage pour DASH-01.

### 2.1 Le résultat qui change la lecture de la campagne précédente

La campagne close avait écarté tout le marché prothétique sur « dimensionné pour 60–90 kg »,
sans jamais chercher les gammes pédiatriques. Elles existent, et plusieurs encadrent
explicitement les 15.1 kg de DASH-01 :

| produit | fabricant | catégorie la plus basse | nature | source |
|---|---|---|---|---|
| Defender | Freedom Innovations | **9–14 kg** (Cat. 1P) | pied ESR pédiatrique, restitution d'énergie | `E-PRD-019` |
| Child's Play Foot | Trulife | dès 13 kg | keel Delrin, pas un composite carbone/verre | `E-PRD-022` |
| Pediatric Formula | Fillauer | **14–20 kg**, montage 38 mm (le plus bas du corpus) | pylône composite ajustable en croissance | `E-PRD-025` |
| 1E93 Runner junior | Ottobock | **15–20 kg** (SPR-1) | lame carbone, **course longue distance uniquement** | `E-PRD-026` |
| Flex-Foot Junior | Össur | **15–24 kg** (Cat. 1) | pied ESR pédiatrique usage général, **pas une lame de sprint** | `E-PRD-020` |
| P-POD Impulse | WillowWood | 9–16 kg (taille 13–14 cm) | composite Pathfinder + talon Kevlar | `E-PRD-023` |

**Nuance décisive, à ne pas perdre en résumé rapide** : aucun de ces produits n'est une lame de
*sprint*. Le tableau de raideur du 1E93 Runner junior marque explicitement « na » dans sa
colonne Sprint pour les cinq tranches (`E-PRD-026`) — c'est un produit de course longue
distance. Et l'Össur **Flex-Run *Junior*** — qui est la vraie lame de sprint de la gamme junior
Össur — ne descend pas sous ≈45 kg malgré son nom (`E-PRD-021`, harmonisé avec `E-PAR-007` en
vague C). Une recherche qui s'arrêterait au nom du produit conclurait à tort. **Aucune lame de
sprint dimensionnée pour 15 kg n'a été trouvée dans ce corpus.**

### 2.2 Zéro prix catalogue pour une lame prothétique — la lacune la plus grave du corpus

C'est le résultat négatif le plus important de toute la campagne, confirmé indépendamment par le
factcheck (`factcheck.md` §7, Q2). Sur 28 entrées produits, **aucune n'a de prix catalogue ou de
devis réellement lu** pour une lame ou un pied prothétique — Ottobock, Össur, Freedom
Innovations et Fillauer ne publient aucun tarif public ; les pages produit affichent
systématiquement « prix conditionné à un compte professionnel » (`E-PRD-005`, `E-PRD-026`,
`E-PRD-014`, `E-PRD-027`). Les deux seules estimations disponibles sont des articles de presse
commerciale, non des tarifs :

| source | fourchette annoncée | convertie en CHF | statut |
|---|---|---|---|
| Align Prosthetics (clinique australienne) | 8 000–30 000+ AUD | ≈4 400–18 000 CHF | `estimation de presse`, `E-PAR-016` |
| Amputee Care Center (clinique Benelux) | 9 400–20 000+ EUR | ≈8 900–19 000 CHF | `estimation de presse`, `E-PAR-017` |

Même à la borne basse de ces estimations non vérifiées, l'écart avec le budget DASH-01 (500 CHF)
est d'un facteur ≈9 à 38× (`E-PAR-016`, corrigé en vague C — la lecture initiale sans conversion
de devise annonçait 15–60×). Le marché d'occasion, seule voie qui pourrait rapprocher ce prix du
budget, n'a **jamais pu être documenté** : deux tentatives eBay ont échoué (blocage anti-bot,
`E-PRD-004`, `E-PAR-010`), un article Newsweek sur les prothèses animales a échoué en HTTP 406
(`E-PRD-017`). C'est une piste ouverte, pas un mur définitif — `web.archive.org` et les forums
d'amputés n'ont pas été essayés faute de temps (`OPEN_QUESTIONS.md` QS-PRD-001).

### 2.3 Lames non prothétiques achetables, avec prix réels

Trois familles offrent un prix catalogue ou revendeur réellement lu, hors circuit prothétique :

| produit | matériau | prix | provenance | source |
|---|---|---|---|---|
| Uukha Alpha (branche d'arc recurve ILF) | 70 % carbone / 30 % verre, Monolith Carbon prepreg | 475 EUR | `prix revendeur lu` (Bogensportwelt) | `E-PRD-008` |
| UCS Spirit Kids (perche de saut à la perche) | verre standard, carbone en option | 266–1 241 USD | `prix catalogue lu` | `E-PRD-028` |
| Plaques Rock West Composites (matière brute) | carbone/verre, 0.03"–3/4" | 8–3 061 USD selon référence | `prix catalogue lu` | `E-PRD-010` |
| OrthoPets (prothèse vétérinaire sur mesure) | non détaillé | 2 125 USD | `prix catalogue lu`, réserve : prix générique de page de catégorie | `E-PRD-016` |

Aucune de ces pistes n'est qualifiée pour la flexion cyclique à haute fréquence d'une course de
sprint sans requalification structurelle (`E-PRD-008` détail).

---

## 3. Ce qui court en compétition — règlement et corpus scientifique

25 entrées relevées (`catalog/paralympic.md`). Vocabulaire : ces épreuves sont **paralympiques**,
pas olympiques, à l'exception de Pistorius en 2012 (400 m et relais, après annulation de son
exclusion par le TAS) — Markus Rehm n'a lui jamais obtenu cette autorisation (`E-PAR-002`,
`E-PAR-012`).

### 3.1 Le règlement — le document le plus informatif du domaine

World Athletics a inversé la charge de la preuve en 2022 (`E-PAR-001`, Reg. 3.3.1) : c'est
désormais à la fédération de démontrer qu'un avantage compétitif global existe, pas à l'athlète
de démontrer son absence — conséquence directe de la sentence TAS Leeper 2020, qui avait jugé
l'ancienne règle illégale (`E-PAR-023b`). Le règlement ne fixe **aucun seuil chiffré de raideur
ou de masse** ; c'est une procédure d'évaluation au cas par cas (`E-PAR-001`).

Point structurant côté classification : seules les classes T/F61-62 (amputation bilatérale) sont
soumises à la hauteur maximale autorisée (MASH) ; les T63-64 (amputation unilatérale, la classe
de Guity, Floors, Rehm) n'ont **aucun plafond de hauteur** (`E-PAR-002`, Rule 6.12.2). La formule
MASH elle-même (`E-PAR-002b`) est une régression anthropométrique multi-variables (hauteur
assise, longueur de cuisse, bras, avant-bras) — document géométrique réutilisable en méthode,
mais dont la validité inter-populationnelle est contestée : l'équipe juridique de Leeper
rapporte que les propres experts de World Athletics auraient reconnu ne pas savoir si la formule
est prédictive hors des populations caucasiennes et asiatiques sur lesquelles elle a été
calibrée (`E-PAR-023b`, argumenté, pas mesuré ; `CONTRADICTIONS.md` X-PAR-001, ouverte).

### 3.2 Le matériel qui gagne, d'après le fabricant

Össur revendique, sur ses propres chiffres de communiqué, 7 des 8 finalistes du 100 m T64
hommes et 9 des 13 concurrents du saut en longueur T64 hommes aux Championnats du monde de Kobe
2024 (`E-PAR-013`) — une position de marché plausible mais **non auditée de façon indépendante**
(revendication du fabricant, pas un décompte tiers).

### 3.3 Le corpus scientifique — la seule mesure indépendante disponible

**Beck, Taboga & Grabowski (2016)** ont caractérisé 55 prothèses réelles de trois fabricants
(Össur, Freedom Innovations, Ottobock) sur un banc de compression, aux angles représentatifs de
la course à 3 et 6 m/s : raideur linéaire 18.0–42.8 kN/m selon modèle, masse et vitesse,
hystérésis 4.28–5.14 % (`E-PAR-008`). C'est la mesure la plus citée de tout ce rapport — voir
§5.1 pour sa conversion en raideur rotationnelle.

**Le débat Pistorius/Rehm n'est jamais tranché scientifiquement**, seulement juridiquement, à
chaque fois en faveur de l'athlète. Weyand & Bundle (2009) concluent à un avantage net de 15–30 %
(`E-PAR-019`, position non lue en primaire, rapportée par leur institution) ; Kram, Grabowski,
McGowan, Brown & Herr (2010) concluent à une preuve insuffisante d'avantage global sur le même
jeu de données (`E-PAR-018`, `CONTRADICTIONS.md` X-PAR-003, ouverte, non tranchée dans ce
rapport). Willwacher et al. (2017), la mesure la plus rigoureuse du corpus (capture de mouvement
+ plateformes de force, saut en longueur), documente une **vitesse d'approche 6.2–7.6 % plus
lente** pour le meilleur athlète amputé sous le genou, compensée par un **travail positif à
l'impulsion supérieur de 12–37 %** — une technique différente, pas un avantage global net, et
les auteurs recommandent des catégories séparées plutôt qu'un jugement de supériorité
(`E-PAR-021`).

### 3.4 Fabrication — la seule fenêtre publique, et elle est étroite

Le brevet Össur US9907676B2 (`E-PAR-022`) est la seule source publique de tout le corpus qui
donne une recette de fabrication chiffrée : drapage hybride carbone/verre 56 %/44 %, épaisseurs
de pli 0.15 mm (UD) et 0.25 mm (tissé), rupture du pied complet à 5300 N (carbone pur) contre
7100 N (hybride) — **+34 % de résistance pour une raideur globale comparable** (revendication du
brevet). C'est un principe général, pas la recette exacte d'un modèle commercial nommé : la
séquence de drapage précise, les paramètres de cuisson et le fournisseur de préimprégné d'un
Cheetah Xtend ou d'un 1E90 restent un secret industriel non documenté publiquement — absence
traitée comme un résultat, pas un oubli (`E-PAR-022` détail).

---

## 4. Qui a déjà fait ça sur un robot

19 entrées relevées (`catalog/robots.md`). Résultat central, vérifié à la source par
l'orchestrateur : **un robot a déjà monté des lames de prothèse humaine réelles, contrairement à
la conclusion de la campagne close.**

### 4.1 Athlete Robot — la réfutation vérifiée

Niiyama, Nishikawa & Kuniyoshi (Univ. Tokyo, 2012) déclarent noir sur blanc, page 390 :
« We modified prosthetic legs intended for a human athlete (Ossur, Flex Foot Cheetah) for the
robotic feet » (`E-ROB-001`, citation vérifiée dans le PDF archivé). Robot de 10 kg, raideur de
lame choisie à 6125 N/m par une méthode de mise à l'échelle publiée (raideur du tendon d'Achille
*in vivo* 150–200 kN/m, mise à l'échelle par le poids du corps, ratio de levier 1:4). **Mesuré
sur le robot physique** : 5 pas de course réels, 2.42 m/s, chute au 5ᵉ pas par retard de réponse
des muscles pneumatiques. Ceci réfute `C-ROB-011` de la campagne close (« aucun robot documenté
n'a monté une lame de prothèse humaine telle quelle ») au sens pratique — la nuance
« modified », pas « telle quelle sans modification », est maintenue (`CONTRADICTIONS.md` X-001).

**Réserve appliquée à sa propre méthode de dimensionnement**, établie en vague B et vérifiée
indépendamment (`E-MOD-018`) : la formule publiée ne se retrouve qu'en divisant la raideur par
le rapport de levier (facteur 4), pas en la transformant en 1/levier² comme l'exige la mécanique
d'un bras de levier — même nature d'erreur que celle déjà relevée par la red team de la campagne
close sur le bras de levier DASH-01. Extrapolée à 15.136 kg, la méthode Niiyama telle
qu'appliquée donne 8 100–10 800 N/m ; corrigée, elle donnerait plutôt ≈2 000–2 700 N/m. Un
facteur ≈4 d'écart selon la lecture — à ne pas citer sans cette réserve.

### 4.2 Aucun gain de vitesse mesuré et contrôlé, nulle part dans ce corpus

Sur les 19 robots relevés, aucun ne fournit de comparaison contrôlée lame-vs-pied-rigide sur le
même robot avec un gain de vitesse ou d'énergie chiffré sans réserve. Le cas le plus proche,
RAMone à jambes continûment compliantes (`E-ROB-008`), revendique une performance « on par with »
une version antérieure à actionneur élastique en série — mais le chiffre mesuré est **0.15 m/s
contre 0.2 m/s**, soit 25 % plus lent, pas une parité (`CONTRADICTIONS.md` X-002, la
contradiction la mieux établie de tout ce corpus). Les gains mesurés les plus solides de ce
catalogue portent sur l'**atténuation d'impact** — réduction de force au posé >60 % pour HyQ
(`E-ROB-019`, source tierce non re-vérifiée), +22 à +66 % de traction pour SpaceBok après ajout
de crampons (`E-ROB-017`) — pas sur la vitesse de course.

### 4.3 La question « parallèle vs non-parallèle » cache une taxonomie à trois catégories

La revue de Chen et al. (2019, `E-ROB-019`) distingue explicitement trois catégories de
compliance robotique, pas deux : compliance **série** d'articulation (SEA classique — la
catégorie de la plupart des robots réputés « à pattes à ressort » : ATRIAS `E-ROB-009`, Cassie
`E-ROB-010`, MABEL `E-ROB-011`, Salto-1P `E-ROB-012`), compliance **parallèle** d'articulation, et
compliance **distale** de jambe — la seule qui ressemble vraiment à une lame au sens prothétique
(Athlete Robot, RHex, RAMone). La revue note explicitement, à propos de BigDog/LittleDog (Boston
Dynamics), que très peu de rapports scientifiques documentent leurs spécifications de compliance
distale — confirmation indépendante que le secret industriel bloque cette famille de robots,
cohérent avec l'absence totale de prix ou de spécification trouvée côté produits commerciaux
(§2.2). Le MIT Cheetah (`E-ROB-013`) pousse la logique à l'extrême inverse : sa philosophie
déclarée est d'**éviter les ressorts physiques**, la compliance perçue au pied étant entièrement
produite par le contrôle en impédance — l'antithèse d'une lame passive.

### 4.4 Échelle et architecture de jambe

L'échelle la plus proche de DASH-01 (15.1 kg) dans ce corpus est Oncilla (5.1 kg, `E-ROB-014`),
qui combine trois éléments élastiques à des échelles différentes (pantographe, segment distal,
torsion au pied) et documente lui-même sa propre mise en garde contre la transposition brute
depuis le MIT Cheetah (33 kg). RHex (7 kg, `E-ROB-007`) offre l'architecture la plus directement
pertinente pour la question « lame en arc fermé » : une jambe en C monolithique en Delrin qui
fait à la fois office de rayon et de ressort radial, raideur mesurée 4500 N/m. Le 3D One-Leg
Hopper de Raibert (17.3 kg, `E-ROB-016`) est le plus proche en masse pure, mais sa compliance est
pneumatique, pas une lame solide.

Un résultat non exploitable mais potentiellement important : BirdBot (`E-ROB-018`) décrirait un
mécanisme de couplage tendon-ressort débrayable réduisant le couple de flexion du genou à 1/10ᵉ
d'une compliance parallèle classique — mais la source n'a pu être lue qu'en résumé (Cloudflare
et DNS bloqués), confiance dégradée à basse, **à ne pas citer comme fait avant relecture directe**
(`OPEN_QUESTIONS.md` QS-002).

---

## 5. Comment modéliser une lame — du calcul de coin de table au FEM

19 entrées relevées (`catalog/modeling.md`). Échelle de modèles, du moins cher au plus cher :

| niveau | modèle | effort | capture la migration du CoP ? | grandes déflexions ? | ID |
|---|---|---|---|---|---|
| 1 | raideur équivalente unique (Euler-Bernoulli) | < 1 h | non | non | `E-MOD-002` |
| 2 | elastica, grandes déflexions | 4–8 h | non (charge fixe en bout) | oui | `E-MOD-003` |
| 3 | poutre effilée EI(x), numérique | 1–3 j | si injecté explicitement | oui | `E-MOD-004` |
| 4 | PRBM 1 segment (Howell) | qq. h | non | oui (jusqu'à 90°) | `E-MOD-005` |
| 5 | PRBM N segments | 1–2 j | oui si contact suit le segment | oui | `E-MOD-006`/`E-MOD-013` |
| 6 | théorie des stratifiés (CLT, matrice ABD) | 2–5 j | non (donne EI, pas la cinématique) | s.o. | `E-MOD-007` |
| 7 | FEM composite (CalculiX/Abaqus) | 1–2 sem. | non par défaut | oui | `E-MOD-008` |
| 8 | roll-over shape (cinématique pure) | qq. h calcul + banc labo | **oui, par construction** | s.o. | `E-MOD-010` |
| 9 | SLIP / spring-mass | qq. h | **non, contact ponctuel par définition** | s.o. | `E-MOD-014` |

**Aucun modèle bon marché ne capture la migration du point de contact**, qui est pourtant le
phénomène qui peut inverser le signe de l'effet de raideur apparente selon la forme de EI(x)
(`C-SIM-006`, campagne close). Le roll-over shape la capture par construction mais exige une
mesure déjà faite (CoP réel instrumenté) — il caractérise une lame existante, il n'en conçoit
pas une nouvelle (`E-MOD-010`, `E-MOD-016`). CalculiX est un solveur FEM composite gratuit
(licence GPL), compatible avec le budget de l'étude, contrairement à Abaqus/ANSYS dont le tarif
n'a pas pu être établi (`E-MOD-008`).

### 5.1 La conversion kN/m → N·m/rad — résultat central de cette campagne

Question verrou posée par l'agent paralympique (`OPEN_QUESTIONS.md` QS-PAR-001) : comment
comparer la seule mesure indépendante disponible (Beck et al., en kN/m) à la cible DASH-01
(en N·m/rad) ? Réponse établie en vague B, corrigée en vague C après vérification indépendante :

**k_θ = k_lin · d²**, où d est le bras de levier perpendiculaire à la ligne d'action de la
force — pas une distance horizontale, correction appliquée après vérification. Le banc de Beck
et al. publie deux grandeurs qui permettent de le borner : la hauteur prothétique testée h
(0.25–0.415 m) et l'angle de charge β (10°–25° selon vitesse et forme de lame), d'où
d = h·sin β ≈ 0.04–0.18 m :

| h (m) | β | d = h·sin β (m) | k_θ pour k_lin = 18.0 → 42.8 kN/m |
|---|---|---|---|
| 0.250 | 25° | 0.106 | 201 → 478 N·m/rad |
| 0.315 | 25° | 0.133 | 319 → 759 N·m/rad |
| 0.415 | 25° | 0.175 | 554 → 1 317 N·m/rad |
| 0.315 | 10° | 0.055 | 54 → 128 N·m/rad |

Cette fourchette (≈50–1300 N·m/rad) recoupe la cible de la campagne close (150–1000 N·m/rad,
elle-même qualifiée « non déterminable à mieux qu'un ordre de grandeur » par sa propre red team)
sur une large plage. **Réserve à ne jamais omettre en la citant** : `h` est une hauteur
*verticale* de banc d'essai, pas une distance le long de l'axe de la lame ni jusqu'à un pivot
anatomique. `d = h·sin β` est une hypothèse de modélisation plausible, pas une mesure directe du
bras de levier réel en course. Et k_θ n'est de toute façon pas une propriété intrinsèque de la
lame : sa valeur dépend du point choisi comme pivot, puisqu'une lame fléchit en continu plutôt
que de tourner autour d'un axe unique (`E-MOD-001`, réserve ajoutée en vague C). Le choix du
pivot — attache proximale du banc, ou axe de cheville DASH-01 — reste à trancher explicitement,
pas à présumer.

### 5.2 Simulation RL — ce que fait le reste du monde

MuJoCo en corps articulés (PRBM) reste la voie dominante rapportée pour représenter une lame en
RL à grande échelle d'entraînement, précisément parce que les éléments déformables natifs
multiplient les degrés de liberté et cassent la parallélisation massive — un compromis
fidélité/débit documenté dans la littérature générale, cohérent avec le choix déjà fait pour le
plant DASH-01 (`C-SIM-001` à `C-SIM-004`, cités par ID, non re-vérifiés dans cette campagne).
Isaac Sim/Lab (PhysX, *soft bodies*), Drake (contact implicite) et Brax (différentiable, JAX)
existent comme alternatives, mais leur coût de pas de temps pour une géométrie de type lame
n'est documenté nulle part dans la littérature accessible cette vague (`E-MOD-019`).

---

## 6. Matériaux et fabrication

26 entrées relevées (`catalog/fabrication.md`).

### 6.1 La figure de mérite, posée avant toute recommandation

Pour un ressort à lame, `FM = σf² / (2·E·ρ)` en flexion. Un matériau à résistance élevée et
module bas stocke plus d'énergie par kilogramme, à contrainte admissible égale, qu'un matériau à
module élevé et résistance proportionnellement plus basse.

| matériau | sollicitation | σf | E | ρ (estimé) | FM (J/kg) | source |
|---|---|---|---|---|---|---|
| carbone SM (T700S) | flexion | 1690 MPa | 120 GPa | 1560 kg/m³ | ≈7 630 | `E-FAB-001` |
| carbone IM (T800H) | flexion | 1710 MPa | 147 GPa | 1570 kg/m³ | ≈6 350 | `E-FAB-002` |
| verre E (66 % Vf) | mixte | 1150 MPa (interpolé) | 45 GPa | 2110 kg/m³ | ≈6 960 | `E-FAB-003` |
| verre S-2 (66 % Vf) | mixte | 2400 MPa (lu) | 60 GPa | 2030 kg/m³ | ≈23 600 | `E-FAB-003` |
| carbone IM (Naito) | traction pure | 3023 MPa | 159 GPa | 1535 kg/m³ | ≈18 700 | `E-FAB-006` |
| verre E (Naito) | traction pure | 1109 MPa | 38 GPa | 1873 kg/m³ | ≈8 640 | `E-FAB-006` |

**Résultat contre-intuitif n°1**, sur des données constructeur homogènes : le carbone
*intermediate modulus* (T800H, plus cher, plus raide) a une figure de mérite **inférieure** au
carbone *standard modulus* (T700S) — 6 350 contre 7 630 J/kg, −17 %. Augmenter E sans augmenter
σf proportionnellement pénalise directement la figure de mérite. Pour un ressort, **le carbone
standard modulus bat le carbone haut de gamme** (`E-FAB-002`).

**Résultat contre-intuitif n°2, et le point le plus disputé du corpus** : sur les données
disponibles, le verre S-2 a la figure de mérite en flexion la plus élevée de tout le jeu de
données — mais ce résultat repose sur **deux sources intéressées et aucune mesure tierce du
S-2** (fiche fabricant AGY `E-FAB-004` + essais internes d'un brevet `E-FAB-003`, aucun revu par
un tiers, correction appliquée en vague C). Le seul jeu de données **mesuré par un tiers
indépendant** de tout ce corpus (Naito 2022, `E-FAB-006`) montre l'inverse : en traction pure et
en fatigue, le carbone domine largement le verre E (18 700 contre 8 640 J/kg, et 2 à 4× en
fatigue). Le classement carbone/verre **s'inverse selon le mode de sollicitation** — traction
pure ici, flexion dans les autres sources — et selon le grade de verre (`CONTRADICTIONS.md`
X-FAB-001, ouverte). **Aucune source de ce corpus ne compare carbone et verre en flexion, au
même protocole et à fraction volumique appariée** — c'est le chaînon manquant qui trancherait la
question, identifié mais pas comblé (`OPEN_QUESTIONS.md` QS-FAB-001).

**Second critère, qui peut inverser la conclusion pratique** : la figure de mérite est un
critère de résistance/énergie, pas de raideur. Le rapport E/ρ (raideur par unité de masse)
favorise très largement le carbone (≈77 pour le carbone SM contre ≈21–30 pour les verres). Si
DASH-01 est limité par la résistance à rupture (marge de sécurité, chocs), le verre S-2 ou un
hybride est mieux fondé ; si DASH-01 est limité par l'encombrement/la masse à raideur cible fixée
— ce qui est probable compte tenu du budget de masse distale visé (≈40 g/jambe, `00_BRIEF_SOTA.md`
§5) — le carbone standard modulus l'emporte. **Cette campagne ne tranche pas laquelle des deux
contraintes domine pour DASH-01** (`E-FAB-007`).

### 6.2 Comment les vraies lames sont fabriquées

Le brevet fondateur Van Phillips (US4822363, 1989, `E-FAB-008`) donne une recette de drapage
réelle et datée : 70 plis de 0.127 mm pour le module haut de gamme (≈102 kg), orientation 0° au
centre (reprise du moment de flexion) et angulaire aux bords (reprise du cisaillement), taper
d'épaisseur justifié explicitement par le moment fléchissant — moins de matière où le moment est
faible. C'est la même logique de « raideur par épaisseur de pli additionnelle » qu'utilisent
encore aujourd'hui les catégories SPR-1 à SPR-5 d'Ottobock (`E-PRD-001`).

**L'interface pied-lame est le mode de ruine numéro un**, documenté indépendamment par deux
fabricants concurrents. Össur (US20130144403, `E-FAB-010`) écrit noir sur blanc : « adapter 300
advantageously does not require holes to be drilled into the attachment portion of the
prosthetic foot. As drilling such holes may weaken the prosthetic foot... » — solution retenue :
un adaptateur métallique creux, résine structurale injectée, jamais de perçage direct du
composite en zone de moment maximal. Freedom Innovations applique le même principe sur son
Defender pédiatrique (« fixation pyramide intégrée sans trous de boulon en avant-pied »,
`E-PRD-019`). Le facteur de concentration de contrainte au bord d'un trou dans un stratifié UD
(Kt ≈ 3 à 6–8 selon le ratio des modules directionnels) explique pourquoi cette règle traverse
l'industrie (`E-FAB-011`, connaissance générale, non calculée spécifiquement pour une géométrie
DASH-01).

### 6.3 Voies de réalisation — seules deux ont un prix catalogue réel dans le budget

| voie | matériau | fournisseur | prix (provenance) | dans le budget 500 CHF ? |
|---|---|---|---|---|
| découpe dans plat commerce | plaque carbone prepreg 2 mm | Suter Kunststoffe, CH | **CHF 85.75**/340×300mm — `prix catalogue lu` | oui, largement |
| drapage maison sous vide | prepreg carbone au m² | Easy Composites, UK | **£192.50** kit (£435 avec pompe) — `prix catalogue lu` | oui |
| impression 3D fibre continue | Kevlar/carbone-Onyx | type Markforged | `NOT DOCUMENTED` | inconnu |
| détournement objet existant | carbone/verre 70/30 | Uukha (branche d'arc) | 475 EUR — `prix revendeur lu` | oui, mais hors qualification fatigue |
| sous-traitance façonnier | sur mesure | Composiflex ou équivalent EU/CH | `NOT DOCUMENTED` — sur devis uniquement | inconnu |
| atelier EPFL LPAC/MAKE | selon équipement | MAKE@EPFL, coach Gavin Waddell, MXH 020 | `NOT DOCUMENTED` — coût horaire non publié | inconnu |

Détail décisif sur l'impression 3D : une étude MDPI (Pertuz-Comas et al. 2022) rapporte une
rupture en fatigue de flexion après seulement 15 à 711 cycles pour du Kevlar imprimé en fibre
continue, à 85–92 % du déplacement statique — un module de flexion ≈25× inférieur et une
résistance ≈15× inférieure à un composite carbone prepreg standard. **Confiance basse** : la
source n'a pu être lue qu'en résumé après trois échecs d'archivage (Akamai) — à confirmer avant
toute décision engageante, mais le signal est net et défavorable (`E-FAB-015`).

### 6.4 Précédents amateurs — recherche active, résultat quasi nul

C'est le trou le plus net de tout le corpus, et il est documenté avec rigueur, pas par défaut de
recherche. La liste curatée de référence de Hackaday.io pour la catégorie prothèses contient
5 projets, **tous sur la main ou le bras**, zéro sur le pied ou la jambe (`E-FAB-020`). e-NABLE,
le plus grand réseau mondial de prothèses amateur imprimées en 3D, est décrit de façon cohérente
et répétée comme concentré sur les mains et les bras — aucune mention de pied ou de lame de
course trouvée (`E-FAB-023`). L'Open Source Leg (Neurobionics Lab, Université du Michigan),
projet institutionnel le plus crédible du domaine, n'a pas pu être documenté sur son composant
pied précisément — après trois tentatives d'accès distinctes, la question reste ouverte : pied
composite sur mesure, ou pied prothétique du commerce boulonné à l'actionneur de cheville
(`E-FAB-022`, `OPEN_QUESTIONS.md` QS-FAB-002). **La culture maker de la prothèse s'est
concentrée sur la main, presque jamais sur le pied de course** — même le fondateur du domaine,
Van Phillips, a procédé par essai-échec physique répété plutôt que par calcul prédictif a priori
(`E-FAB-009`). Il n'y a pas de recette amateur à suivre.

### 6.5 Ressources EPFL

MAKE@EPFL / LPAC (Laboratory for Processing of Advanced Composites), accès supervisé, local
MXH 020, coach nommé Gavin Waddell, contact make@epfl.ch. Ré-vérifié deux fois à 7 jours
d'intervalle, contenu identique (`E-FAB-024`). Coût horaire, liste d'équipement précise et
conditions d'accès pour un projet hors cours **ne sont pas publiés** — cinq questions concrètes
à poser directement à Gavin Waddell sont listées dans `E-FAB-025`, aucune n'a de réponse
inventée dans ce corpus.

---

## 7. Les voies — acheter, usiner, draper, détourner, sous-traiter

| voie | ce qui existe | prix connu ? | délai | verrou principal |
|---|---|---|---|---|
| **acheter, prothétique adulte/junior** | oui, plusieurs gammes pédiatriques encadrent 15 kg (§2.1) | non — zéro prix trouvé, estimations de presse à ≈9–38× le budget | B2B, `NOT DOCUMENTED` | aucune n'est une lame de *sprint* ; accès B2B via prothésiste uniquement |
| **acheter, non prothétique détourné** | branche d'arc, perche, plaque brute | oui, 8–2 125 USD/EUR selon produit | stock à 12 semaines | jamais qualifié pour flexion cyclique à fréquence de course |
| **usiner dans du plat commerce** | plaque carbone prepreg pré-cuite, Suisse | oui, CHF 42.90–756.30 | stock rapide en Suisse | pas de taper ni d'orientation 0° optimisée — lame sous-optimale en fatigue sans retouche |
| **draper soi-même** | kit prepreg + four domestique | oui, £192.50–435 | expédition UK, `NOT DOCUMENTED` en jours | compétence à acquérir, porosité/mauvaise cuisson comme risque principal ; zéro précédent amateur pour calibrer l'effort réel |
| **sous-traiter** | Composiflex (USA) et équivalents confirmés exister | non — sur devis uniquement, aucun devis obtenu | `NOT DOCUMENTED` | rien de chiffré sans contact direct |
| **atelier EPFL** | LPAC/MAKE confirmé, contact nommé | non — coût horaire non publié | `NOT DOCUMENTED`, formation préalable requise | conditions d'accès à un projet hors cours non publiées |

---

## 8. Recommandation argumentée

**Cette section répond à une question précise : si vous allez plus loin, acheter ou concevoir —
et dans quelle direction. Elle ne recommande pas, et n'a pas mandat de recommander, si vous devez
aller plus loin du tout ; cette question est celle de `research/blade/`, tranchée NO-GO le
2026-09-14 sur d'autres motifs (falsifiabilité du contact, priorité au workspace).**

**Acheter n'est pas une option chiffrable à ce stade, quelle que soit l'échelle.** Même en
ignorant la question de l'échelle — qui, elle, est résolue : des gammes pédiatriques existent
et encadrent 15 kg — aucun prix catalogue n'a été trouvé pour une lame prothétique, chez aucun
des quatre fabricants majeurs couverts. Les deux seules estimations disponibles, non
indépendantes l'une de l'autre et non vérifiables, placent le coût entre 9 et 38 fois le budget
de 500 CHF même à leur borne la plus basse. Et le seul produit qui serait à la fois dans
l'échelle *et* une vraie lame de sprint — le pendant junior du Flex-Run — n'existe pas : la
version junior de cette gamme précise reste dimensionnée adulte malgré son nom. **Acheter du
prothétique est à écarter, pas sur un principe, mais faute de tout prix documentable dans ce
budget.**

**Fabriquer est chiffrable, et deux voies tiennent dans le budget dès aujourd'hui.** Découpe
dans une plaque de carbone prepreg pré-cuite (Suter Kunststoffe, Suisse, CHF 85.75 pour une
plaque de 340×300 mm en 2 mm) ou drapage maison sous vide et cuisson au four domestique (Easy
Composites, £192.50 en kit complet). Les deux prix sont réellement lus, pas estimés.

**Entre les deux, la découpe de plat commercial est le point de départ le plus défendable, pas
le drapage.** Trois raisons convergentes, et non une seule :

1. **Aucun précédent amateur n'existe pour calibrer le risque du drapage.** La recherche active
   de cette campagne dans les deux plus grandes communautés maker de prothèse (Hackaday.io,
   e-NABLE) ne trouve aucun projet de lame de course, seulement des mains et des bras. Même le
   fondateur du domaine a cassé ses premiers prototypes avant d'aboutir. Un premier essai de
   drapage sans aucune référence amateur à suivre porte un risque d'échec matériel élevé et
   difficile à borner a priori.
2. **La découpe de plat permet une itération rapide et peu coûteuse**, ce qui compte
   particulièrement compte tenu du point précédent : plusieurs plaques peuvent être commandées
   et découpées pour le prix d'un seul kit de drapage, sans dépendre d'une compétence à acquérir
   (mise sous vide sans porosité, gestion de la rampe de température).
3. **Le carbone standard modulus, disponible en plat, est défendable sur le critère qui compte
   probablement le plus pour DASH-01.** Le budget de masse distale visé (≈40 g/jambe) suggère
   que la contrainte dominante est la raideur au poids le plus faible (E/ρ), pas la résistance à
   la rupture — et sur ce critère, le carbone bat très largement le verre (facteur ≈3). La
   figure de mérite qui favorise le verre S-2 repose par ailleurs sur deux sources intéressées
   sans aucune mesure tierce, alors que la supériorité du carbone en E/ρ est établie sur des
   fiches constructeur normalisées ASTM.

**Le drapage maison, ou un hybride carbone/verre inspiré du brevet Össur, reste la voie de
second recours** — si un premier prototype en plat valide le concept et qu'une meilleure tenue
en fatigue ou un profil de raideur effilé (taper, orientation 0°/angulaire comme documenté par
le brevet Van Phillips) devient nécessaire. Ce n'est pas le premier geste recommandé, faute de
précédent pour en borner l'effort et le taux d'échec.

**Ce qui renverserait cette recommandation, explicitement :**

- Un devis réel de Composiflex, d'un façonnier suisse/UE, ou de l'atelier EPFL LPAC, arrivant
  sous le budget et sous 2 semaines — la sous-traitance battrait alors la fabrication maison sur
  la qualité et la fiabilité, sans le risque d'un premier essai raté.
- Un prix réel trouvé sur le marché d'occasion pour une lame pédiatrique — piste jamais aboutie
  dans cette campagne, pas définitivement fermée.
- Une comparaison carbone/verre en flexion, au même protocole et à fraction volumique appariée
  — le chaînon manquant identifié en §6.1 — qui montrerait que le verre S-2 l'emporte aussi sur
  ce mode de sollicitation, pas seulement sur des sources non indépendantes. Ceci renverserait le
  choix du matériau, pas la voie de réalisation.
- Si la contrainte dominante de DASH-01 s'avère être la résistance à rupture plutôt que la
  raideur au poids — question non tranchée par cette campagne (§6.1) — le verre ou un hybride
  deviendrait le choix par défaut.

---

## 9. Ce qui n'a pas été trouvé

Une synthèse honnête doit ceci autant que ce qu'elle affirme. Par ordre de conséquence pour une
décision :

- **Aucun prix catalogue ni devis pour une lame prothétique**, chez aucun des quatre fabricants
  majeurs couverts (§2.2). C'est la lacune structurelle qui rend la comparaison acheter/concevoir
  incomplète côté achat.
- **Aucun devis de sous-traitance obtenu**, malgré un fournisseur confirmé compétent
  (Composiflex). Aucun fournisseur suisse/UE équivalent identifié spécifiquement.
- **Le marché d'occasion de lames pédiatriques est resté non documenté**, deux tentatives ayant
  échoué techniquement sans contournement par `web.archive.org` ou forums spécialisés.
- **Aucune comparaison carbone/verre en flexion, au même protocole, à fraction volumique
  appariée** — le point qui trancherait le débat matériau du §6.1.
- **La séquence de drapage exacte, les paramètres de cuisson et le fournisseur de préimprégné
  d'un modèle commercial nommé** (Cheetah Xtend, Flex-Run, 1E90) — secret industriel confirmé,
  pas un oubli de recherche.
- **Aucune rupture de lame documentée sur un robot**, dans les 19 entrées robotiques — le mode
  de ruine côté robotique est un trou complet du corpus.
- **La valeur numérique du rayon de roll-over effectif** pour une lame ESR ou de sprint
  spécifique — sources bloquées par anti-bot des deux côtés.
- **Les articles fondateurs de la biomécanique de la course** (Blickhan 1989, McMahon & Cheng
  1990, Farley & Gonzalez 1993/1996) — jamais lus en primaire, bloqués par paywall Elsevier.
  Conséquence directe : l'exposant d'échelle 0.67 qui sert de contre-exemple à la méthode Niiyama
  (§4.1) n'est lui-même pas vérifié à la source.
- **Aucun texte intégral des sentences TAS** (Pistorius 2008, Leeper 2020) — deux sites rendus
  en JavaScript, non contournés par `web.archive.org` faute de temps.
- **Le contenu vérifié de BirdBot** (Science Robotics 2022) — potentiellement le mécanisme le
  plus pertinent du corpus robotique pour une compliance passive efficace, mais bloqué par
  Cloudflare et DNS, non exploitable en l'état.
- **Le coût de pas de temps d'un flex/soft-body pour une géométrie de type lame**, dans MuJoCo,
  Isaac PhysX ou Drake FEM implicite — aucune source ne le chiffre.

Ces lacunes ont chacune une piste concrète de levée, listée dans `OPEN_QUESTIONS.md` (10
questions ouvertes) et dans les sections « OUVERT » de chaque catalogue.
