> **Status (added 2026-12-18):** working catalogue of the state of the art, kept as it was written. The conclusions are in [`../REPORT.md`](../REPORT.md).
> **Date of the study:** 2026-09-16 to 2026-09-22. **Language:** French.
> **Where things are now:** The cited documents belong to third parties and are not published: the names `sources/…` are listed with their addresses in [`SOURCES.md`](../SOURCES.md). The working files `CONTRADICTIONS.md`, `OPEN_QUESTIONS.md`, `factcheck.md` and the briefs are not published.

# Catalogue robotique — état de l'art des lames et de la compliance distale

Agent `ROB`. Reprend l'archive déjà constituée (`sources/ROB-001` à `ROB-016`, préfixe hérité
d'une vague interrompue) et la complète (`ROB-017` à `ROB-024`, numérotée en continuité). Les
identifiants de catalogue sont `E-ROB-NNN`, distincts des noms de fichiers `sources/ROB-NNN`.

Point de départ bibliographique : `research/blade/findings/robotics.md` (13 robots, close le
2026-09-14). Sa conclusion principale, citée telle qu'écrite dans `C-ROB-011` : **« aucun robot
documenté n'a monté une lame de prothèse humaine telle quelle »**. L'entrée `E-ROB-001`
ci-dessous la réfute directement, à la source primaire re-vérifiée.

---

### E-ROB-001 — Athlete Robot (Niiyama, Nishikawa, Kuniyoshi — Univ. Tokyo / MIT)
- **quoi** : `prototype`
- **origine** : Ryuma Niiyama et al., *Advanced Robotics* 26 (2012) 383–398, « Biomechanical
  Approach to Open-Loop Bipedal Running with a Musculoskeletal Athlete Robot » ; version
  antérieure (2010) documentée par designboom
- **url** : DOI 10.1163/156855311X614635 ; https://www.designboom.com (article Niiyama, déc. 2010)
- **archive** : `sources/ROB-001_niiyama_athlete_2012.pdf` (16 p., lu intégralement) ;
  `sources/ROB-015_niiyama-athlete_designboom_2010.html` — consultés le 2026-09-21
- **chiffres** : masse ≈ 10 kg ; hauteur corps 1.2 m ; cuisse 0.3 m ; tibia 0.36 m ; longueur de
  jambe utilisée pour le nombre de Froude l = 0.663 m. **Pied = lame élastique**, modélisée comme
  ressort de translation, raideur choisie **k = 6125 N/m** (issue d'une étude de simulation
  kick-and-bounce, Fig. 9-10 de la source). Raideur cible dérivée de la raideur *in vivo* du
  tendon d'Achille humain (150–200×10³ N/m), mise à l'échelle du poids du corps avec un ratio de
  levier 1:4 à la cheville, pour un humain de 70 kg → intervalle converti 5250–7250 N/m ; la
  raideur réelle de la lame du robot est dans cet intervalle (déclaration des auteurs). **Mesuré** :
  5 pas de course réels, ≈ 4 m parcourus, vitesse moyenne mesurée **2.42 m/s (8.7 km/h)**, par
  capture de mouvement Vicon + 3 plaques de force Kistler à 600 Hz. Nombre de Froude Fr = v²/gl =
  0.90. Vitesse initiale imposée par un lanceur-catapulte pneumatique (2.0 m/s cible, dispersion
  mesurée ±5 % sur 10 tirs).
- **prix** : `NOT DOCUMENTED` — prototype académique, non commercialisé
- **applicabilité DASH-01** : `analogique` — échelle de masse (10 kg) proche de DASH-01 (15 kg,
  ordre de grandeur comparable), mais bipède complet vs jambe DASH-01 ; démontre qu'une raideur
  distale mise à l'échelle du poids du corps est une méthode reproductible.
- **confiance** : haute — source primaire, revue par les pairs, lue intégralement
- **détail** : **Point central : les auteurs déclarent explicitement avoir modifié des lames de
  prothèse pour athlète humain (Ossur Flex-Foot Cheetah) pour en faire les pieds du robot** —
  citation exacte, p.390 : « We modified prosthetic legs intended for a human athlete (Ossur, Flex
  Foot Cheetah) for the robotic feet. » Ceci **réfute directement** `C-ROB-011` de la campagne
  précédente (« aucun robot documenté n'a monté une lame de prothèse humaine telle quelle ») — voir
  `CONTRADICTIONS.md` X-001. Nuance : « modified » n'est pas « telle quelle » au sens strict — la
  lame a été adaptée (probablement découpée/raccourcie pour la taille du robot 10 kg vs un
  sprinteur adulte ~70-90 kg), donc c'est un détournement de pièce de prothèse humaine réelle, pas
  un montage sans modification. **Échec/limite documenté** : le robot tombe après le 5ᵉ pas ; la
  4ᵃ foulée montre un double pic de force de réaction au sol, interprété par les auteurs comme un
  appui raté ; cause identifiée : décalage temporel entre commande moteur et contact réel au sol
  (retard de réponse des muscles pneumatiques), insuffisant pour soutenir le robot aux pas
  suivants. Aucune comparaison directe lame-vs-pied-rigide n'est faite dans ce papier : le
  gain de la lame n'est pas quantifié contre une alternative, seulement contre l'absence de
  contrôle actif de cheville (bell-shaped GRF sans impulsion, attribué à la compliance).
- **contredit** : rien côté chiffres — contredit la **conclusion** de `C-ROB-011` (voir
  `CONTRADICTIONS.md` X-001)

---

### E-ROB-002 — Mowgli (Niiyama, Nagakubo, Kuniyoshi — Univ. Tokyo / AIST)
- **quoi** : `prototype`
- **origine** : R. Niiyama, A. Nagakubo, Y. Kuniyoshi, ICRA 2007, « Mowgli: A Bipedal Jumping and
  Landing Robot with an Artificial Musculoskeletal System »
- **url** : IEEE ICRA 2007, ThC5.2, pp. 2546–2551
- **archive** : `sources/ROB-003_niiyama-mowgli_cmu_2007.pdf` (6 p., lu intégralement) — consulté
  le 2026-09-21
- **chiffres** : masse ≈ **3 kg** ; hauteur jambes tendues **0.9 m** ; 6 muscles pneumatiques
  McKibben (mono- et bi-articulaires) ; segments modélisés avec masses ponctuelles (pied 0.1 kg,
  tibia 0.1 kg, cuisse 0.1 kg, HAT 1.1 kg). **Mesuré** : saut vertical réel, hauteur **0.26 m**
  (pied au sol) ; saut sur chaise de **0.4 m** réussi (mouvement dynamique du corps complet), soit
  >50 % de la hauteur du corps. Pas de vitesse de course — c'est un robot de saut, pas de sprint.
- **prix** : `NOT DOCUMENTED`
- **applicabilité DASH-01** : `analogique` — masse (3 kg) très inférieure à DASH-01, mais
  démontre l'usage d'un ressort passif d'antagonisme à la cheville sur un système musculo-
  squelettique pneumatique, prédécesseur direct de l'Athlete Robot (E-ROB-001) par les mêmes
  auteurs.
- **confiance** : haute — source primaire, lue intégralement
- **détail** : **Pas de lame de type prothétique.** Le pied est un segment articulé (3 DOF :
  hanche, genou, cheville) avec un ressort passif d'antagonisme à la cheville (Fig. 8), pas une
  lame monobloc élancée. Squelette en pièces polymères et « os » en carbone FRP (fibre de
  carbone renforcée), mais c'est le châssis global qui est en composite, pas spécifiquement une
  lame de pied. Limite documentée par les auteurs : robustesse démontrée seulement en simulation
  (comparaison commande par muscle-tendon vs par couple stocké, sous perturbation) ; le travail
  futur annoncé (jamais confirmé dans une publication ultérieure trouvée dans cette recherche)
  est d'étendre à d'autres mouvements que le saut.
- **contredit** : rien

---

### E-ROB-003 — ACHIRES (Ishikawa Vision & Sensing Lab, Univ. Tokyo → Tokyo Univ. of Science)
- **quoi** : `prototype`
- **origine** : Tamada, Ikarashi, Yoneyama, Tanaka, Yamakawa, Senoo, Ishikawa — Humanoids 2014 ;
  version étendue *J. Robotics Soc. Japan* 33(7), 2015, pp. 482–489
- **url** : https://ishikawa-vision.org (page laboratoire) ; DOI 10.7210/jrsj.33.482
- **archive** : `sources/ROB-002_achires_ishikawa-vision_2015.html` ;
  `sources/ROB-002b_jstage_achires_abstract_2015.html` — consultés le 2026-09-21
- **chiffres** : longueur de jambe **0.14 m** (très petit robot de laboratoire). Vision à haute
  vitesse **600 fps**. Vitesse de course rapportée **4.2 km/h (≈1.17 m/s)** sur la page labo ;
  le résumé J-Stage (source indépendante, revue par les pairs) affiche un résultat différent et
  plus précis : **nombre de Froude ≈ 1.0**, présenté comme « la plus haute valeur rapportée pour
  un robot bipède non-aviaire ». Masse : `NOT DOCUMENTED` dans les deux sources consultées.
- **prix** : `NOT DOCUMENTED`
- **applicabilité DASH-01** : `nulle` — **aucune compliance ni lame** dans ce robot ; la stratégie
  est purement le contrôle par vision rapide (600 fps) sans planification ZMP, sur des jambes
  rigides. Cité ici comme cas de contraste : vitesse relative élevée (Fr≈1.0) obtenue sans aucune
  compliance distale.
- **confiance** : moyenne — deux sources secondaires (page labo + résumé), pas le corps complet
  de l'article J-Stage (payant, non récupéré)
- **détail** : Le nom est un acronyme, *Actively Coordinated High-speed Image-processing Running
  Experiment System*. Le contrôle repose sur un retour visuel à 600 fps pour détecter l'instant
  d'atterrissage et recorriger la posture aérienne, pas sur une dynamique passive de jambe. Le
  robot exécute aussi un salto en cours de course. **Cherché sans trouver** : aucune mention de
  ressort, lame ou élément élastique dans les deux sources — à confirmer sur le corps complet du
  papier J-Stage (payant) si le point devient bloquant.
- **contredit** : rien

---

### E-ROB-004 — KAIST Raptor (Park, Lee, Lee, Kim, Kim — KAIST, 2014)
- **quoi** : `prototype`
- **origine** : J.W. Park et al., *Electronics Letters* 50(10), 2014, « Design of biped robot
  inspired by cats for fast running » ; couverture presse contemporaine (SingularityHub)
- **url** : Wikipedia « Raptor (robot) » ; https://singularityhub.com/2014/06/13/... ; IEEE Xplore
  07057424 (paywall, non récupéré, cf. échecs ci-dessous)
- **archive** : `sources/ROB-004_kaist-raptor_wikipedia_2026.html` ;
  `sources/ROB-017_kaist-raptor_singularityhub_2014.html` — consultés le 2026-09-21
- **chiffres** : masse **3 kg**. **Vitesse mesurée 46 km/h (12.8 m/s), pointe ponctuelle 48 km/h
  (13.3 m/s)** — **mais sur tapis roulant, robot attaché à une potence de sécurité et câblé pour
  l'alimentation** (source SingularityHub, qui insiste explicitement sur cette réserve : « the bot
  is tethered for power and attached to a support boom »). Ce n'est **pas** une course libre au
  sol. Un moteur électrique par jambe.
- **prix** : `NOT DOCUMENTED`
- **applicabilité DASH-01** : `analogique` — masse proche (3 kg vs 15 kg DASH-01, mais robot
  bipède complet donc jambe individuelle plus légère), architecture de lame directement
  pertinente.
- **confiance** : moyenne — Wikipedia + presse tech, pas le papier IEEE lui-même (paywall) ; les
  deux sources s'accordent sur les chiffres clés (46-48 km/h, 3 kg), ce qui remonte la confiance
  au-dessus de « basse »
- **détail** : « The robot moves itself with a pair of carbon/epoxy composite blade legs »
  (Wikipedia). Détail structurel : jambe = **lame composite carbone/époxy**, explicitement conçue
  pour absorber l'énergie de choc et réduire la masse/l'inertie de rotation de la jambe (finalité
  déclarée). Inspiration visuelle vélociraptor (dinosaure bipède qui s'équilibre avec sa queue).
  Élément de type « tendon d'Achille non-linéaire » mentionné dans le successeur Raptor 2
  (E-ROB-005) comme composant de stockage/restitution d'énergie — probablement le même principe
  sur Raptor 1 mais non confirmé sur les sources disponibles.
- **contredit** : rien

---

### E-ROB-005 — KAIST Raptor 2 (Lee, Park, Lee, Kim, Kim — KAIST, 2015)
- **quoi** : `publication` (résumé de conférence, conception uniquement)
- **origine** : J. Lee, J. Park, J. Lee, K.-S. Kim, S. Kim, Dynamic Walking 2015 (abstract),
  « Raptor 2: Design of fast biped robot for 3D environments using active tail stabilization »
- **url** : https://manojsrinivasan.org/dynamic-walking/AbstractsFolder/Lee2_2015_DW.pdf
- **archive** : `sources/ROB-018_kaist-raptor_manojsrinivasan-abstract_2015.pdf` — consulté le
  2026-09-21
- **chiffres** : hauteur **470 mm**, masse **7 kg**. Structure de jambe à 9 barres sous-actionnée,
  un seul actionneur par jambe, angle de hanche incliné 9°/jambe. **Aucun résultat sur robot
  physique** : le papier précise explicitement que les résultats actuels sont des simulations
  statiques et dynamiques 2D (stabilisation de tangage par queue), pas des essais matériels. Vitesse
  cible non chiffrée dans ce résumé (comparaison faite au robot FastRunner, 35.4 km/h en
  **simulation** — pas Raptor 2 lui-même).
- **prix** : `NOT DOCUMENTED`
- **applicabilité DASH-01** : `analogique` — échelle de masse plus proche (7 kg) que Raptor 1.
- **confiance** : moyenne — résumé de conférence (2 pages, pas un article complet), mais source
  primaire directe des auteurs, lue intégralement
- **détail** : Jambe décrite comme « robust carbon composite leg » sur le schéma (Fig. 1), avec
  un élément « non-linear Achilles tendon, shock absorbing, energy restoration » explicitement
  annoté sur la figure — **c'est la première mention explicite et nommée d'un tendon d'Achille
  artificiel non-linéaire dans cette famille de robots KAIST**, mais **aucune valeur de raideur
  ni de matériau détaillé** n'est donnée dans ce résumé de 2 pages. Ajout d'une queue active à
  pales tournantes (« fan blade spinning tail ») pour la stabilisation en tangage/roulis, motivée
  par la limite de la queue longue rigide du MIT Cheetah (citée comme limitation d'un tiers).
  **Statut : conçu et simulé, pas construit ni testé** au moment de cette publication — à vérifier
  si une suite a été publiée (non trouvée dans cette recherche).
- **contredit** : rien

---

### E-ROB-006 — KAIST Hound (Shin, Hong, Woo, Choe, Son, Kim, Kim, Lee, Hwangbo, Park — KAIST, 2022)
- **quoi** : `prototype`
- **origine** : Y.-H. Shin et al., ICRA 2022, « Design of KAIST HOUND, a Quadruped Robot Platform
  for Fast and Efficient Locomotion with Mixed-Integer Nonlinear Optimization of a Gear Train »
- **url** : https://junny-kim.github.io (page auteur, avec PDF lié)
- **archive** : `sources/ROB-005_kaist-hound_junnykim_2022.html` — consulté le 2026-09-21
- **chiffres** : masse **45 kg**. **Mesuré** : trot courant à **3 m/s** avec commande prédictive
  non linéaire (NMPC), démontré sur robot réel ; franchissement de pente 22°, marche de 3.2 km,
  franchissement d'obstacle de 35 cm — tous décrits comme démontrés sur le robot physique.
- **prix** : `NOT DOCUMENTED`
- **applicabilité DASH-01** : `nulle` pour la lame — **ce robot n'a pas de compliance distale
  documentée** dans la source consultée (page auteur + résumé). L'optimisation porte sur le train
  d'engrenages, pas sur une lame de pied. Cité comme cas de contraste : un robot de la même
  filiation KAIST que Raptor, mais qui n'utilise pas de lame composite au pied.
- **confiance** : moyenne — page auteur avec résumé complet, pas le PDF complet lu
- **détail** : Optimisation mixte-entière du rapport de réduction du train d'engrenages pour
  minimiser le coût énergétique à une vitesse cible de trot de 3 m/s ; prise en compte de la
  dissipation thermique du contrôleur moteur. **Cherché sans trouver** : aucune mention de pied
  compliant, ressort ou lame dans le résumé disponible — à vérifier sur le PDF complet (lien
  disponible mais non téléchargé dans cette vague).
- **contredit** : rien

---

### E-ROB-007 — RHex (Saranli, Buehler, Koditschek — Univ. Michigan / McGill, 2001)
- **quoi** : `prototype`
- **origine** : U. Saranli, M. Buehler, D.E. Koditschek, *IJRR* 20(7), 2001, pp. 616–631, « RHex:
  A Simple and Highly Mobile Hexapod Robot »
- **url** : DOI 10.1177/02783640122067570
- **archive** : `sources/ROB-006_saranli-rhex_cmu_2001.pdf` (16 p., lu intégralement) — consulté
  le 2026-09-21
- **chiffres** : masse totale **7 kg**, dont chaque jambe **≈10 g**. Longueur de jambe **17.5 cm**
  (mesurée du sol à l'axe du réducteur, robot debout). Largeur max du corps 52 cm. **Raideur
  radiale mesurée expérimentalement : ≈4500 N/m** dans la région de fonctionnement attendue.
  **Mesuré** : vitesse moyenne **0.55 m/s** en translation avant en simulation validée par le
  robot réel (Fig. 7 + texte), soit V/L ≈ 1.04 body-length/s — le tableau récapitulatif de
  l'article situe RHex au-dessus de tous les hexapodes comparés dans la littérature à l'époque
  (Table 1, incluant Adaptive Suspension Vehicle 3200 kg à 1.1 m/s, Sprawlita 0.27 kg à 0.42 m/s).
- **prix** : `NOT DOCUMENTED`
- **applicabilité DASH-01** : `analogique` — échelle de masse la plus proche de DASH-01 parmi les
  robots à pattes non-bipèdes de ce catalogue (7 kg vs 15 kg) ; architecture de jambe en C
  directement pertinente pour la question parallèle/non-parallèle.
- **confiance** : haute — source primaire, lue intégralement
- **détail** : **Architecture de jambe = arc en C**, tige de Delrin (polyoxyméthylène) de 1 cm de
  diamètre, cintrée en C pour augmenter la compliance radiale et permettre le serrage sur l'arbre
  du réducteur. Une seule jambe tourne à 360° (pas de flexion/extension articulée), la compliance
  est **structurelle et continue**, pas une lame plate élancée type prothèse. C'est l'architecture
  « arc fermé / roue à rayon unique compliant » de la typologie demandée par l'utilisateur : la
  jambe agit à la fois comme rayon de roue et comme ressort radial, contrôlant la direction de la
  force de réaction au sol contrairement à une roue pure (qui ne contrôle que la composante
  horizontale par friction).
- **contredit** : rien

---

### E-ROB-008 — RAMone à jambes continûment compliantes (Bendfeld & Remy — Univ. Stuttgart, 2024)
- **quoi** : `prototype`
- **origine** : R. Bendfeld, C.D. Remy, arXiv:2411.06948, 2024, « Bipedal walking with continuously
  compliant robotic legs »
- **url** : https://arxiv.org/abs/2411.06948
- **archive** : `sources/ROB-016_bendfeld-ramone_arxiv_2024.pdf` (converti en texte, lu
  intégralement) — consulté le 2026-09-21
- **chiffres** : masse totale **10.9 kg**, hauteur **685 mm**. Tibia remplacé par une **plaque
  d'acier à ressort courbée en demi-cercle**, 500 mm de long × 2 mm épais × 50 mm large, rayon de
  courbure 120 mm avec 60 mm de fixation droite à chaque extrémité (fabricant : Gutekunst
  Formfedern, spécification personnalisée). Pied imprimé 3D fixé à l'extrémité distale via un axe
  de cheville passif rotatif. **Mesuré** : marche stable à **0.15 m/s** (vitesse commandée et
  atteinte, mesurée sur 10 s). **Comparaison directe mesurée** : la version antérieure du même
  robot RAMone, avec actionneur élastique en série (SEA) classique, avait atteint **0.2 m/s**
  (référence citée [13] dans le papier).
- **prix** : `NOT DOCUMENTED`
- **applicabilité DASH-01** : `directe` pour la géométrie (lame en C au tibia, pied distal
  articulé) — masse du robot complet (10.9 kg) proche de DASH-01 (15 kg).
- **confiance** : haute — source primaire (arXiv, texte intégral converti en texte lisible), lue
  intégralement
- **détail** : **Point important pour la colonne gain revendiqué vs gain mesuré** : les auteurs
  écrivent que « the performance of the proposed system is on par with that achieved using
  traditional SEAs on the same platform » (revendication), mais le chiffre mesuré est **0.15 m/s
  contre 0.2 m/s** pour la version SEA — soit **25 % plus lent**, pas « on par » au sens strict. À
  signaler comme écart claim/mesure (voir `CONTRADICTIONS.md` X-002). **Limite documentée
  explicitement par les auteurs** : ils ne peuvent tirer aucune conclusion quantitative sur le
  gain de masse/coût/complexité, car le robot utilisé était une plateforme SEA existante avec les
  éléments élastiques simplement désactivés — « we inherited the complexity and weight of the SEA
  without utilizing its advantages ». Limitation de mouvement additionnelle : tangage du corps
  bloqué mécaniquement pour simplifier le contrôle. Le papier cite explicitement RHex (E-ROB-007,
  jambes en fibre de verre semi-circulaires) et SpaceBok (E-ROB-017) comme précédents d'usage de
  compliance structurelle.
- **contredit** : la revendication interne du papier lui-même (« on par ») contredit son propre
  chiffre mesuré — `CONTRADICTIONS.md` X-002

---

### E-ROB-009 — ATRIAS 1.0, monopode (Grimes & Hurst — Oregon State Univ., 2012)
- **quoi** : `prototype`
- **origine** : J.A. Grimes, J.W. Hurst, CLAWAR 2012, « The Design of ATRIAS 1.0, A Unique
  Monopod, Hopping Robot »
- **url** : mime.oregonstate.edu/research/drl
- **archive** : `sources/ROB-007_grimes-atrias-monopod_osu_2012.pdf` (7 p., lu intégralement) —
  consulté le 2026-09-21
- **chiffres** : masse et hauteur de hanche `NOT DOCUMENTED` dans ce papier court (à chercher dans
  Hubicki et al. 2016 IJRR sur ATRIAS complet, non archivé dans cette vague). Jambe en quatre
  barres = 10 % seulement de la masse totale de la jambe équivalente à une jambe massless du
  modèle SLIP (déclaration des auteurs, pas de valeur absolue donnée). **Aucune vitesse ni gain
  mesuré** dans cette source — c'est un papier de conception mécanique, pas de résultats de
  locomotion chiffrés.
- **prix** : `NOT DOCUMENTED`
- **applicabilité DASH-01** : `analogique` — architecture pertinente (ressort en série type
  lame), mais échelle non documentée ici.
- **confiance** : haute pour la description mécanique, **basse pour toute conclusion de
  performance** (aucune n'est donnée)
- **détail** : Compliance = **lame de ressort en fibre de verre (fiberglass leaf spring)**, placée
  **en série entre chaque moteur et sa liaison en fibre de carbone**, PAS au pied — c'est une
  compliance d'actionneur (joint series compliance au sens de la taxonomie E-ROB-024), pas une
  lame distale de type prothèse. Le ressort donne une raideur de jambe globale équivalente
  **non-linéaire, adoucissante** (« softening spring »), bien que le modèle SLIP visé suppose une
  raideur linéaire — divergence explicitement discutée par les auteurs. **Échec/limite documenté
  explicitement** : la compliance en série de l'actionneur de hanche (pour le pas latéral) cause
  des « oscillations indésirables » en phase de vol, car le contrôleur doit basculer brutalement
  entre régulation de force (appui) et maintien de position (vol) — problème de stabilité de
  contrôle induit directement par la compliance en série, non résolu dans ce prototype (les
  auteurs indiquent avoir contourné le problème en ignorant les ressorts et en faisant un contrôle
  de position approximatif basé sur la cinématique de la potence, solution qualifiée par eux-mêmes
  de non viable pour un bipède 3D sans attache).
- **contredit** : rien

---

### E-ROB-010 — Cassie (Reher, Ma, Ames — Caltech/Agility Robotics, via Georgia Tech, 2019)
- **quoi** : `prototype`
- **origine** : J. Reher, W.-L. Ma, A.D. Ames, ECC 2019, « Dynamic Walking with Compliance on a
  Cassie Bipedal Robot »
- **url** : https://github.com/agilityrobotics/agility-cassie-doc
- **archive** : `sources/ROB-008_reher_cassie_2019.pdf` (7 p., lu intégralement) — consulté le
  2026-09-21
- **chiffres** : masse totale **33.32 kg** (valeur utilisée dans le modèle de contrôle du papier).
  Robot fabriqué par Agility Robotics. **Mesuré** : marche sur place stable démontrée sur
  matériel réel (limit cycles genou/hanche enregistrés sur 10 s), pas de vitesse de déplacement
  horizontal chiffrée dans cette source (expérience limitée au stepping-in-place comme preuve de
  concept).
- **prix** : `NOT DOCUMENTED` — Cassie est un produit commercial d'Agility Robotics, mais le prix
  n'apparaît pas dans cette source ; à chercher auprès du fabricant directement
- **applicabilité DASH-01** : `analogique` — masse (33 kg) plus de deux fois DASH-01.
- **confiance** : haute — source primaire, lue intégralement
- **détail** : Compliance = **ressorts à lame (leaf springs) au talon et au tibia**, en fibre de
  verre selon la doc technique d'Agility Robotics (mécanisme à 6 barres avec 2 lames, référence
  externe corroborée par recherche complémentaire — non lue en primaire dans ce papier-ci, à
  vérifier sur la doc constructeur). Dans le modèle de contrôle, les articulations de lame sont
  traitées comme des liaisons rigides avec un ressort rotationnel au pivot. **Limite documentée
  explicitement** : la masse relativement faible des lames peut rendre la matrice d'inertie du
  modèle complet mal conditionnée numériquement, complication citée comme un défi direct pour la
  conception de contrôleurs basés sur cette structure compliante — c'est un problème de modélisation
  induit par la compliance distale, pas juste un détail d'implémentation.
- **contredit** : rien

---

### E-ROB-011 — MABEL (Grizzle, Hurst, Morris, Park, Sreenath — Univ. Michigan, 2009)
- **quoi** : `prototype`
- **origine** : J.W. Grizzle et al., ACC 2009, « MABEL, A New Robotic Bipedal Walker and Runner » ;
  Wikipedia « MABEL (robot) » comme source secondaire de vérification
- **url** : Wikipedia MABEL (robot)
- **archive** : `sources/ROB-009_mabel_grizzle-acc_2009.pdf` (7 p., lu intégralement) ;
  `sources/ROB-009b_mabel_wikipedia_2026.html` — consultés le 2026-09-21
- **chiffres** : masse **56 kg** (papier primaire) / **65 kg** (Wikipedia — écart non résolu, voir
  `CONTRADICTIONS.md` X-003, probablement deux configurations ou versions différentes). Hauteur de
  hanche **1 m**. Pieds ponctuels (**pas de lame**). **Mesuré** : marche stable à **1.1 m/s** sur
  surface plane (papier primaire, 2009) ; Wikipedia rapporte une vitesse de pointe ultérieure
  **3.6 m/s (3.06 m/s pic mesuré selon le tableau Wikipedia)** — probablement un résultat
  postérieur au papier de 2009 (course, pas seulement marche), non retrouvé en source primaire
  dans cette vague.
- **prix** : `NOT DOCUMENTED`
- **applicabilité DASH-01** : `nulle` pour la lame (pas de lame), `analogique` pour l'architecture
  de ressort en série.
- **confiance** : haute pour le papier 2009, moyenne pour les chiffres Wikipedia non re-vérifiés à
  la source primaire
- **détail** : Compliance = **grand ressort unilatéral en série** dans la transmission de chaque
  jambe (au niveau de la « leg-shape », pas au pied), qui ne pousse jamais en extension au-delà de
  sa longueur de repos — conçu pour absorber le choc à l'atterrissage et stocker l'énergie de
  compression, PAS pour restituer une poussée active. Pieds ponctuels : le contact au sol est
  géométriquement un point, aucune lame ni surface élastique distale. Robot attaché à une potence
  de sécurité (marche/course en cercle, 2D approché). **Historique d'échec documenté sur
  Wikipedia** (source secondaire, non re-vérifiée en primaire) : un câble de sécurité a été ajouté
  après une première chute du robot lors de tests sur terrain irrégulier.
- **contredit** : écart de masse interne à cette entrée — `CONTRADICTIONS.md` X-003

---

### E-ROB-012 — Salto-1P (Haldane, Yim, Fearing — UC Berkeley, 2017)
- **quoi** : `prototype`
- **origine** : D.W. Haldane, J.K. Yim, R.S. Fearing, IROS 2017, « Repetitive extreme-acceleration
  (14-g) spatial jumping with Salto-1P »
- **url** : https://people.eecs.berkeley.edu/~ronf/PAPERS/dhaldane-iros17.pdf
- **archive** : `sources/ROB-019_haldane-salto1p_berkeley-pdf_2017.pdf` (7 p., converti en texte,
  lu) — consulté le 2026-09-21. Tentative d'archivage de la page presse Berkeley
  (`sources/ROB-010_salto-1p_berkeley-news_2019.html`) **bloquée par Cloudflare** — échec
  documenté, contournement réussi via le PDF du laboratoire.
- **chiffres** : masse **0.098 kg**, longueur de jambe active **14.4 cm**. **Mesuré** : saut
  vertical debout **1.25 m**, sauts répétés en continu à plus de **1 m** de hauteur, saut
  horizontal jusqu'à **2 m**, facteur de service (duty factor) mesuré aussi bas que **0.077**
  (plus bas que le plus bas facteur observé pour un membre unique de guépard au sprint), 772 sauts
  enregistrés dans le jeu de données, accélérations en phase d'appui mesurées **jusqu'à 14 g**.
- **prix** : `NOT DOCUMENTED`
- **applicabilité DASH-01** : `nulle` — échelle de masse trois ordres de grandeur sous DASH-01
  (98 g vs 15 kg), aucune loi d'échelle applicable directement.
- **confiance** : haute — source primaire, lue
- **détail** : Compliance = **actionneur élastique en série (SEA)**, jambe en série de 8 barres de
  fibre de carbone reliées par des axes en aluminium, PAS une lame distale monobloc. La déflexion
  du ressort en série est surveillée par capteur pour l'estimation de force. Le robot instancie
  littéralement le modèle SLIP (masse ponctuelle sur jambe-ressort sans masse). Contrôle de
  l'attitude en vol par propulseurs aérodynamiques et queue inertielle équilibrée — pas pertinent
  pour la question lame, mais illustre une classe de solution alternative (jambe légère + poussée
  aérodynamique plutôt que lame élastique lourde).
- **contredit** : rien

---

### E-ROB-013 — MIT Cheetah, actionneur proprioceptif (Wensing, Wang, Seok, Otten, Lang, Kim — MIT, 2017)
- **quoi** : `prototype` (papier de conception d'actionneur, résultats de locomotion cités d'un
  papier antérieur)
- **origine** : P.M. Wensing et al., *IEEE Trans. Robotics* 33(3), 2017 (auteur's proof daté 2016),
  « Proprioceptive Actuator Design in the MIT Cheetah »
- **url** : DOI 10.1109/TRO.2016.2640183
- **archive** : `sources/ROB-011_wensing-mit-cheetah_mit-edu_2017.pdf` (14 p., converti en texte,
  lu) — consulté le 2026-09-21
- **chiffres** : quadrupède, masse du corps **mb = 32 kg** (paramètre du modèle), masse de jambe
  **ml = 3 kg**, masse totale de l'actionneur de jambe **3.65 kg** (moteurs 2.00 kg + train
  d'engrenages en acier traité 0.42 kg + châssis 1.23 kg). Raideur en série utilisée dans l'étude
  de bande passante : **ks = 70 N·m/rad**. **Mesuré (cité d'un papier antérieur, Seok et al.
  2013)** : trot jusqu'à **6 m/s**, course jusqu'à **6 m/s**, saut par-dessus obstacles jusqu'à
  **80 % de la longueur de jambe nominale**, temps de contact au sol ≈ **60 ms** à 6 m/s en bond.
- **prix** : `NOT DOCUMENTED`
- **applicabilité DASH-01** : `analogique` — masse totale (~35 kg estimée) plus de deux fois
  DASH-01 ; principe d'actionneur transposable indépendamment de l'échelle.
- **confiance** : haute — source primaire, lue
- **détail** : **Point le plus important pour la question série/parallèle** : la philosophie
  déclarée du MIT Cheetah est explicitement d'**éviter les ressorts physiques** et d'obtenir la
  compliance par contrôle en impédance sur un actionneur à faible rapport de réduction et haute
  transparence de couple (« proprioceptive actuation »). La compliance qui existe à 70 N·m/rad
  dans l'étude de bande passante est étudiée comme un paramètre de conception théorique d'une
  éventuelle SEA, PAS comme un composant installé sur le robot final — le Cheetah 2 réel n'a pas
  de ressort de jambe physique, la « compliance » ressentie au pied est **virtuelle**, produite
  par la boucle de contrôle. C'est l'antithèse directe d'une lame passive : tout le gain vient de
  l'électronique/contrôle, pas de la structure.
- **contredit** : rien directement, mais **nuance conceptuelle** la prémisse de toute la campagne
  (« lame = structure élastique passive ») — à signaler dans `OPEN_QUESTIONS.md`

---

### E-ROB-014 — Oncilla (Spröwitz, Tuleu, Ajallooeian, Vespignani, Möckel, Eckert, Ijspeert et al. — EPFL/MPI, 2018)
- **quoi** : `prototype`
- **origine** : A. Spröwitz et al., arXiv:1803.06259, *Frontiers in Robotics and AI* (soumis), « Oncilla
  robot: a versatile open-source quadruped research robot with compliant pantograph legs »
- **url** : https://arxiv.org/abs/1803.06259
- **archive** : `sources/ROB-012_sprowitz-oncilla_arxiv_2018.pdf` (26 p., converti en texte, lu) —
  consulté le 2026-09-21
- **chiffres** : masse **4.5 kg sans batterie, 5.1 kg avec batterie 4500 mAh**. Jambe : longueur
  min/debout/max = **0.11 / 0.16 / 0.18 m**. Masse de jambe **0.22 kg sans actionneurs, 0.6 kg
  avec**. **Trois éléments élastiques distincts documentés avec raideur** : ressort diagonal du
  pantographe **k = 5.8 N/mm**, ressort parallèle remplaçant un segment du pantographe (flexion du
  segment distal sous charge) **k = 7.4 N/mm**, ressort de torsion au pied **k = 1.21 N·mm/°**.
  **Mesuré** : trot avant à vitesse moyenne **0.55 m/s** (essai enregistré), vitesse de pointe de
  trot **0.63 m/s** (3.5 Hz), marche arrière **0.78 m/s** à 4 Hz. Coût de transport (COT) mesuré
  sur robot **attaché** (m = 4.5 kg) : **3.2 J/(N·m)** à 0.63 m/s, **9.6 J/(N·m)** à très basse
  vitesse arrière, **2.8 J/(N·m)** à 0.71 m/s en simulation Webots recalée.
- **prix** : `NOT DOCUMENTED` — projet open-source, plans/BOM disponibles mais prix non chiffré
  dans cette source
- **applicabilité DASH-01** : `directe` — c'est **l'échelle de masse la plus proche de DASH-01
  parmi tout ce catalogue** (5.1 kg vs 15 kg, même ordre de grandeur, facteur ~3), et le papier
  compare explicitement au **MIT Cheetah 33 kg, COT 0.5 J/(N·m) à 6 m/s** en notant la différence
  d'échelle (Hyun et al.) — donc le papier lui-même fait le travail de mise en garde contre la
  transposition brute demandé par le brief.
- **confiance** : haute — source primaire, lue intégralement
- **détail** : **Architecture pertinente pour la question parallèle/non-parallèle** : la jambe
  Oncilla combine (a) un ressort diagonal de pantographe (parallèle à la structure porteuse), (b)
  un ressort remplaçant un maillon du pantographe qui permet la flexion du segment distal sous
  charge (élément série/structurel), et (c) un ressort de torsion localisé au pied (compliance
  distale pure). Les trois agissent en même temps à des échelles différentes — pas un choix
  binaire série-vs-parallèle mais une combinaison. Continuation directe de Cheetah-cub (1.1 kg) ;
  chaque fonctionnalité ajoutée (DOF d'abduction, capteurs, batterie) a augmenté la masse de
  1.1 kg à 5.1 kg — **loi d'échelle empirique explicite et documentée** entre deux générations du
  même robot, rare dans ce corpus.
- **contredit** : rien

---

### E-ROB-015 — HASTA, hopper monopode à raideur réglable (Chen, Kwon, Wu, Chen — 2025)
- **quoi** : `prototype`
- **origine** : R. Chen, J. Kwon, K. Wu, W.-H. Chen, arXiv:2508.02873, 2025, « Tunable Leg
  Stiffness in a Monopedal Hopper for Energy-Efficient Vertical Hopping Across Varying Ground
  Profiles »
- **url** : https://arxiv.org/abs/2508.02873
- **archive** : `sources/ROB-013_hasta-tunable-hopper_arxiv_2025.pdf` (7 p., converti en texte,
  lu) — consulté le 2026-09-21
- **chiffres** : masse du corps (sans orteil) **2.5 kg**, masse de l'orteil **0.3 kg**, soit masse
  totale ≈ **2.8 kg**. Raideur de sol émulée testée sur une plage **2400–5400 N/m**. Jambe :
  contient un châssis en **fibre de carbone imprimée en 3D** et un tube semi-circulaire en
  aluminium de 2.5 pouces, précompression jusqu'à 23 mm. Actionnement de raideur réglable par
  **trois chambres pneumatiques** (bellows) commandées en temps réel. **Mesuré** : hauteur apex de
  rebond en fonction de la raideur de jambe réglée, pour chaque combinaison de raideur/amortissement
  de sol testée — la raideur optimale mesurée varie selon le sol (jambes plus souples
  meilleures sur sol mou amorti, jambes plus rigides meilleures sur sol dur peu amorti), confirmant
  l'hypothèse testée par les auteurs.
- **prix** : `NOT DOCUMENTED`
- **applicabilité DASH-01** : `analogique` — échelle de masse (2.8 kg) sous DASH-01 (15 kg) mais
  plus proche que MIT Cheetah/Cassie ; démontre une méthode d'ajustement actif de raideur qui
  reste un ressort physique (pas juste virtuel/contrôle).
- **confiance** : haute — source primaire, lue intégralement
- **détail** : Robot **contraint verticalement** (rail vertical, un seul DOF de saut), pas un
  hopper libre en translation — donc pertinent pour la relation raideur/rebond, pas pour une
  démonstration de course. C'est le seul robot de ce catalogue où la raideur de jambe est
  **activement modulée en temps réel** par actionnement pneumatique plutôt que fixée à la
  conception — pertinent pour toute stratégie DASH-01 qui envisagerait une raideur ajustable
  plutôt qu'une lame figée.
- **contredit** : rien

---

### E-ROB-016 — 3D One-Leg Hopper (Raibert, Brown, Chepponis, Murthy — MIT Leg Lab, 1983-1984)
- **quoi** : `prototype`
- **origine** : M.H. Raibert, H.B. Brown Jr., M. Chepponis, *IJRR* 3:75–92, 1984, « Experiments in
  Balance with a 3D One-Legged Hopping Machine »
- **url** : http://www.ai.mit.edu/projects/leglab/robots/3D_hopper/3D_hopper.html
- **archive** : `sources/ROB-014_raibert-3d-hopper_sagepub_1984.html` (**tentative bloquée**, page
  SAGE renvoie un défi JavaScript, contenu non récupéré) ;
  `sources/ROB-020_raibert-3dhopper_mit-leglab_2026.html` (page laboratoire MIT, **récupérée avec
  succès**, contournement de l'échec initial) — consultée le 2026-09-21
- **chiffres** : masse **17.3 kg (38 lbs)**, hauteur **1.10 m (43.5 in)**. **Mesuré** : vitesse de
  course maximale enregistrée **2.2 m/s (4.8 mph)**, sur le robot réel, en 3D libre (pas sur
  potence de sécurité fixe — le robot maintient son propre équilibre).
- **prix** : `NOT DOCUMENTED`
- **applicabilité DASH-01** : `analogique` — masse la plus proche de DASH-01 après RHex (17.3 kg
  vs 15 kg, quasiment le même ordre de grandeur) parmi tout ce catalogue.
- **confiance** : moyenne — page laboratoire officielle (source institutionnelle mais résumé, pas
  l'article IJRR complet lui-même) ; les chiffres (masse, hauteur, vitesse) sont cohérents avec
  les citations croisées trouvées par recherche complémentaire (résumé SAGE non lu directement)
- **détail** : **Pas de lame composite** — la jambe change de longueur par un **système
  hydraulique-pneumatique**, la hanche actionnée à 2 axes est motorisée par hydraulique, et la
  jambe elle-même par **air comprimé** (ressort pneumatique, pas un ressort à lame solide). C'est
  historiquement le précédent de toute la lignée des hoppers/SLIP (ATRIAS E-ROB-009, Salto-1P
  E-ROB-012 le citent implicitement via la littérature du domaine), mais **la nature de sa
  compliance est un ressort à air, pas une lame**. Contrôle : trois sous-systèmes séparés (vitesse
  de course, attitude du corps, hauteur de saut) — approche de contrôle désormais classique dans
  tout le domaine. **Échec/limite** : `NOT DOCUMENTED` dans la page laboratoire consultée — à
  chercher directement dans l'article IJRR complet (non récupéré, paywall SAGE).
- **contredit** : rien

---

### E-ROB-017 — SpaceBok (ETH Zürich / ZHAW, 2018-2021)
- **quoi** : `prototype`
- **origine** : Page laboratoire Robotic Systems Lab (ETH Zürich) ; H. Kolvenbach et al.,
  arXiv:2106.01974, 2021, « Traversing Steep and Granular Martian Analog Slopes With a Dynamic
  Quadrupedal Robot »
- **url** : https://rsl.ethz.ch/robots-media/spacebok.html ; https://arxiv.org/abs/2106.01974
- **archive** : `sources/ROB-021_spacebok_ethz-rsl_2026.html` ;
  `sources/ROB-022_spacebok_granular-slopes_arxiv-abs_2021.html` (page résumé — le PDF complet a
  échoué au téléchargement, connexion réinitialisée deux fois, contournement partiel via la page
  abstract) — consultés le 2026-09-21
- **chiffres** : hauteur de hanche **500 mm**, masse **22 kg** (page ETH ; une autre source
  secondaire trouvée en recherche complémentaire indique 20 kg — écart mineur non résolu, deux
  configurations possibles). **Mesuré** (papier granulaire) : surface de pied élargie à **110
  cm²** réduit l'enfoncement à un niveau acceptable sur sol très collapsible (ES-1) ; ajout de
  **12 mm de crampons (grousers)** augmente la traction de **22 % à 66 %** sur milieu granulaire
  par rapport à un pied sans crampon — gain quantifié et mesuré. Saut : hauteur max mesurée en
  saut simple **1.05 m** (plus du double de la hauteur de hanche) ; vitesse de marche mesurée
  **1 m/s** (simulation en gravité lunaire : jusqu'à 1.1 m/s).
- **prix** : `NOT DOCUMENTED`
- **applicabilité DASH-01** : `analogique` — masse (22 kg) proche de DASH-01, mécanisme de jambe à
  chaîne cinématique parallèle optimisée explicitement pour intégrer des éléments élastiques
  parallèles pour le saut.
- **confiance** : haute pour les chiffres de la page ETH (source institutionnelle directe) ;
  moyenne pour le détail du changement de pied (résumé du papier lu, corps complet non récupéré)
- **détail** : **Cas de retrait de compliance distale, avec nuance importante** : les pieds
  d'origine étaient en **fibre de carbone pour réduction de masse** ; ils ont ensuite été
  **remplacés par des pieds plans passifs-adaptatifs avec crampons** pour la locomotion sur sol
  granulaire (Mars/Lune analogique). **Ce n'est pas un abandon de la compliance suite à un échec
  structurel** — c'est un changement de fonction : le nouveau pied optimise la surface de contact
  et la traction sur sol meuble, pas la restitution d'énergie. Les deux objectifs (légèreté/
  restitution d'énergie vs traction sur sol granulaire) sont en tension et ont mené à deux designs
  de pied différents sur le même robot, documentés comme modules interchangeables.
- **contredit** : rien

---

### E-ROB-018 — BirdBot (Badri-Spröwitz et al. — Max Planck Institute for Intelligent Systems, 2022)
- **quoi** : `publication`
- **origine** : *Science Robotics* 7, eabg4055, 2022, « BirdBot achieves energy-efficient gait with
  minimal control using avian-inspired leg clutching »
- **url** : https://www.science.org/doi/10.1126/scirobotics.abg4055
- **archive** : **échec d'archivage** — `sources/ROB-023_birdbot_science-abstract_2022.html`
  contient un défi Cloudflare (« Just a moment... »), pas le contenu de la page. Tentative de repli
  vers `biodesign.berkeley.edu` échouée (résolution DNS impossible depuis cette machine). Contenu
  ci-dessous reconnu comme **résumé de recherche web, pas une lecture de source primaire** —
  confiance dégradée en conséquence.
- **chiffres** : `NOT DOCUMENTED` avec confiance suffisante — le résumé de recherche indique une
  réduction du couple de flexion du genou à **1/10ᵉ** de ce qui serait nécessaire pour une jambe à
  élasticité parallèle non-débrayable de même cinématique, mais ce chiffre n'a pas été vérifié
  contre le texte intégral de l'article.
- **prix** : `NOT DOCUMENTED`
- **applicabilité DASH-01** : `NOT DOCUMENTED` — ne peut être jugée sans lecture de la source
  primaire
- **confiance** : **basse** — source non lue directement, résumé de moteur de recherche seulement
- **détail** : Mécanisme décrit : un réseau de tendons-ressorts qui bascule rapidement les segments
  détendus de la jambe en état chargé au contact au sol (« clutch » auto-engageant/désengageant),
  distribue la charge entre articulations, et permet un désengagement rapide au décollage par
  énergie stockée élastiquement — approche qui remplace le contrôle actif rapide par un couplage
  mécanique intrinsèque. **Ceci est un exemple potentiellement important de compliance
  parallèle+débrayable pour la course efficace, mais l'entrée doit être retraitée en vague B avec
  un accès réussi au texte intégral avant d'être utilisée pour une décision.**
- **contredit** : rien — signalé comme question ouverte (voir `OPEN_QUESTIONS.md` QS-002)

---

### E-ROB-019 — Revue de taxonomie de la compliance physique en jambe robotique (Chen, Liang, Zhu, Liu — Northeastern Univ. / Harbin Inst. Tech., 2019)
- **quoi** : `publication` (article de revue)
- **origine** : J. Chen, Z. Liang, Y. Zhu, C. Liu, *Sensors* 19(24), 5351, 2019, « Towards the
  Exploitation of Physical Compliance in Segmented and Electrically Actuated Robotic Legs: A
  Review Focused on Elastic Mechanisms »
- **url** : DOI 10.3390/s19245351 ; https://pmc.ncbi.nlm.nih.gov/articles/PMC6960854/
- **archive** : `sources/ROB-024_elastic-mechanisms-review_pmc_2020.html` — consulté le 2026-09-21
- **chiffres** : Revue, pas de chiffre de robot unique — mais rassemble des chiffres mesurés tiers
  utiles : **HyQ (quadrupède hydraulique)** : réduction de la force d'impact au posé mesurée
  **>60 %** avec des ressorts linéaires de raideur variable en distal, comparé à une jambe sans
  cette compliance (source citée [83][84] dans la revue, non re-vérifiée en primaire ici — à
  vérifier). **Spring Flamingo (Pratt, 1996)** : vitesse de marche mesurée **1.25 m/s**, bande
  passante de contrôle de force **≈15 Hz**, franchissement de pentes **>15°** — robot bipède à
  compliance série (SEA) au niveau articulaire, pas distale. **StarlETH** : masse **25 kg**,
  dimensions 710×640×580 mm, compliance série sur les 3 DOF de chaque jambe (câbles/chaînes +
  ressorts).
- **prix** : `NOT DOCUMENTED`
- **applicabilité DASH-01** : `analogique` — source de taxonomie et de méthode, pas un robot
  spécifique à transposer.
- **confiance** : haute pour la taxonomie et les citations de premier niveau (article de revue
  publié, peer-reviewed, lu directement) ; **moyenne** pour les chiffres tiers cités (HyQ, Spring
  Flamingo) qui n'ont pas été re-vérifiés à leur source primaire dans cette vague — noté comme
  reprise de deuxième main, conformément à la règle du brief.
- **détail** : **Taxonomie directement utile pour répondre à la question parallèle/non-parallèle**
  posée par l'utilisateur — la revue distingue explicitement trois catégories, pas deux : (1)
  **compliance série d'articulation** (SEA classique — moteur rigide + ressort en série, ex.
  Spring Flamingo, StarlETH, ATRIAS E-ROB-009, Cassie E-ROB-010, MABEL E-ROB-011) ; (2)
  **compliance parallèle d'articulation** (ressort en parallèle de l'actionneur, pas en série) ;
  (3) **compliance distale de jambe** (ressort logé dans le segment terminal qui touche le sol,
  ex. BigDog/LittleDog/Lauron V/HITCR-II — la catégorie la plus proche d'une « lame »). La revue
  note explicitement, pour BigDog et LittleDog (Boston Dynamics) : **« Unfortunately, there are
  few scientific reports that exist for the design specifications of such distal compliance »** —
  confirmation indépendante que le secret industriel bloque cette famille de robots, cohérent avec
  ce qu'a probablement trouvé la campagne produit (`PRD`/`PAR`) côté commercial.
- **contredit** : rien directement, mais fournit le cadre qui montre que la distinction demandée
  par l'utilisateur (parallèle vs non-parallèle) est en réalité une distinction à trois catégories,
  pas deux — à signaler dans `OPEN_QUESTIONS.md` QS-001 pour que l'orchestrateur ajuste le
  vocabulaire du rapport final si besoin.

---

## Récapitulatif — gain revendiqué vs gain MESURÉ, masse, hauteur de hanche

| ID | robot | masse | hauteur hanche/corps | compliance / lame | gain **revendiqué** | gain **MESURÉ** |
|---|---|---|---|---|---|---|
| E-ROB-001 | Athlete Robot | 10 kg | 1.2 m (corps) | lame distale, Ossur Flex-Foot Cheetah modifiée, k=6125 N/m | course agile bio-inspirée | 5 pas, 2.42 m/s, chute au 5ᵉ pas |
| E-ROB-002 | Mowgli | 3 kg | 0.9 m | ressort passif cheville (pas une lame) | saut >50% hauteur corps | saut réel 0.26 m (vertical), 0.4 m (sur chaise) |
| E-ROB-003 | ACHIRES | `NOT DOCUMENTED` | 0.14 m (jambe) | aucune | Fr le plus haut pour bipède non-aviaire | Fr≈1.0 mesuré ; 4.2 km/h (page labo) |
| E-ROB-004 | KAIST Raptor | 3 kg | `NOT DOCUMENTED` | lame carbone/époxy | plus rapide qu'Usain Bolt | 46-48 km/h **sur tapis roulant, attaché** |
| E-ROB-005 | KAIST Raptor 2 | 7 kg | 0.47 m | lame carbone + « tendon Achille non-linéaire » | course 3D stable | **aucun** — simulation seule |
| E-ROB-006 | KAIST Hound | 45 kg | `NOT DOCUMENTED` | aucune documentée | locomotion rapide efficace | trot 3 m/s mesuré sur robot réel |
| E-ROB-007 | RHex | 7 kg | jambe 0.175 m | jambe en C, Delrin, 4500 N/m | mobilité intrinsèque en terrain accidenté | 0.55 m/s mesuré (record hexapode à l'époque) |
| E-ROB-008 | RAMone (compliant continu) | 10.9 kg | 0.685 m | tibia lame acier à ressort, C | « on par » avec SEA classique | 0.15 m/s, **contre 0.2 m/s** pour la version SEA — *plus lent*, pas « on par » |
| E-ROB-009 | ATRIAS 1.0 | `NOT DOCUMENTED` | `NOT DOCUMENTED` | lame fibre de verre en série (actionneur, pas pied) | validation de concept SLIP | aucun chiffre de locomotion publié dans cette source |
| E-ROB-010 | Cassie | 33.32 kg | `NOT DOCUMENTED` | lames fibre de verre talon/tibia | marche dynamique robuste | marche sur place stable démontrée ; pas de vitesse chiffrée ici |
| E-ROB-011 | MABEL | 56 kg (65 kg Wikipedia) | 1 m | ressort série unilatéral, pied ponctuel | marcheur et coureur performant | 1.1 m/s marche mesurée (2009) ; 3.6 m/s pic cité (Wikipedia, non re-vérifié) |
| E-ROB-012 | Salto-1P | 0.098 kg | jambe 0.144 m | SEA carbone, pas lame distale | saut extrême répété | 1.25 m saut debout, >1 m répété, 14 g mesurés |
| E-ROB-013 | MIT Cheetah (actionneur) | ~35 kg | `NOT DOCUMENTED` | **aucune — compliance virtuelle par contrôle** | efficacité + agilité | 6 m/s trot/course (cité d'un papier antérieur), 80% longueur jambe en saut |
| E-ROB-014 | Oncilla | 5.1 kg | jambe max 0.18 m | pantographe + 2 ressorts + torsion pied | locomotion versatile efficace | 0.63 m/s pointe, COT 3.2 J/(Nm) — mesurés |
| E-ROB-015 | HASTA | 2.8 kg | jambe (rail vertical) | ressort réglable pneumatique | raideur optimale dépend du sol | apex de rebond mesuré selon raideur — hypothèse confirmée |
| E-ROB-016 | 3D One-Leg Hopper | 17.3 kg | 1.1 m | ressort à air (pas lame) | équilibre 3D par contrôle simple | 2.2 m/s mesuré, robot libre |
| E-ROB-017 | SpaceBok | 22 kg | 0.5 m | pied carbone → pied plan+crampons (fonctions différentes) | traction améliorée en sol granulaire | +22 à +66% traction mesurée après ajout crampons |
| E-ROB-018 | BirdBot | `NOT DOCUMENTED` | `NOT DOCUMENTED` | tendon-ressort débrayable | couple réduit à 1/10 vs élastique parallèle classique | **non vérifié — archive échouée, confiance basse** |
| E-ROB-019 | (revue, HyQ cité) | HyQ: `NOT DOCUMENTED` ici | `NOT DOCUMENTED` | ressort distal variable | réduction impact au posé | >60% réduction mesurée (source tierce, non re-vérifiée) |

**Lecture de ce tableau** : sur 19 entrées, **une seule** (E-ROB-001, Athlete Robot) monte une
pièce dérivée d'une prothèse humaine réelle. **Aucune** entrée ne fournit une comparaison
contrôlée lame-vs-rigide sur le même robot avec un gain de vitesse ou d'énergie mesuré et chiffré
sans réserve — le cas le plus proche (E-ROB-008, RAMone) montre en réalité une **régression**
mesurée (0.15 contre 0.2 m/s) sous une revendication de parité. Les gains mesurés les plus solides
de ce catalogue portent sur l'**atténuation d'impact** (HyQ >60 %, SpaceBok +22-66% traction), pas
sur la vitesse de course.
