> **Status (added 2026-12-18):** working catalogue of the state of the art, kept as it was written. The conclusions are in [`../REPORT.md`](../REPORT.md).
> **Date of the study:** 2026-09-16 to 2026-09-22. **Language:** French.
> **Where things are now:** The cited documents belong to third parties and are not published: the names `sources/…` are listed with their addresses in [`SOURCES.md`](../SOURCES.md). The working files `CONTRADICTIONS.md`, `OPEN_QUESTIONS.md`, `factcheck.md` and the briefs are not published.

# Catalogue fabrication — matériaux, procédés, interface, voies de réalisation, précédents amateurs

Agent `FAB`. IDs `E-FAB-NNN`. Sources archivées dans `research/blade-sota/sources/` sous le
préfixe `FAB-NNN`. Vague B — reprises de vague A citées par leur ID (`E-PAR-NNN`, `E-PRD-NNN`,
`E-ROB-NNN`).

**Écrit au fil de l'eau** : ce fichier est étendu entrée par entrée, pas en une passe finale.

---

## 1. Matériaux — la figure de mérite d'abord, la recommandation ensuite

### Pourquoi cette section commence par une formule, pas par un matériau

Un ressort à lame stocke une énergie spécifique par unité de masse bornée par
`U_max/m = sigma_f^2 / (2 E rho)` en flexion pure élastique linéaire (contrainte de rupture au
fibre extrême `sigma_f`, module de Young `E`, masse volumique `rho`) — c'est la **figure de
mérite** que ce mandat impose de poser avant toute recommandation matériau. Un matériau à
`sigma_f` élevé et `E` bas stocke plus d'énergie par kilogramme pour une même contrainte
admissible qu'un matériau à `E` élevé et `sigma_f` proportionnellement plus bas — c'est
exactement pourquoi le verre, moins raide que le carbone mais capable d'une déformation à
rupture bien plus grande, peut gagner ce ratio malgré une résistance absolue plus faible.

**Choix de métrique pour une lame : flexion, pas traction.** Une lame de pied travaille en
flexion 3 points/console, où le côté concave est comprimé et le côté convexe est tendu. Pour un
stratifié UD carbone/époxy, la résistance en compression est systématiquement plus basse que la
résistance en traction (`E-FAB-002`/`E-FAB-003` ci-dessous : flexion ≈ 60 % de la traction pour
le même matériau) — la rupture en flexion est pilotée par la face comprimée, pas la face tendue.
`sigma_f` doit donc être lu en **résistance à la flexion (ASTM D790)**, pas en résistance à la
traction (ASTM D3039), sous peine de surestimer l'énergie stockable admissible. Les entrées
ci-dessous distinguent les deux à chaque fois qu'elles sont disponibles.

### E-FAB-001 — Toray T700S, fibre de carbone standard modulus, fiche technique constructeur
- **quoi** : `fournisseur` (fiche technique matériau)
- **origine** : Toray Composite Materials America (Toray Industries, Japon/USA)
- **url** : https://www.toraycma.com/wp-content/uploads/T700S-Data-Sheet.pdf
- **archive** : `sources/FAB-001_toray-t700s-datasheet_2024.pdf` — consulté le 2026-09-21
- **chiffres — revendication constructeur, méthode d'essai normalisée citée dans la fiche** :
  fibre seule : résistance à la traction **4 900 MPa**, module de traction **230 GPa**,
  déformation à rupture **2.1 %**, masse volumique **1.80 g/cm³**. **Composite UD normalisé à
  60 % de fraction volumique de fibre, cuit à 130 °C avec époxy #2592 (ASTM D3039/D790)** :
  résistance à la traction **2 860 MPa**, module de traction **134 GPa**, résistance à la
  **flexion 1 690 MPa**, module de flexion **120 GPa**, résistance en compression **1 450 MPa**.
- **prix** : `NOT DOCUMENTED` sur cette fiche (fiche technique, pas commerciale) — voir
  `E-FAB-012`/`E-FAB-013` pour des prix catalogue de plaques/prepreg carbone réellement lus
  (corrigé depuis `E-FAB-013`/`014`/`015`, `factcheck.md` E-FCK-021 : `E-FAB-014` n'a pas de prix,
  `E-FAB-015` est l'impression 3D)
- **applicabilité DASH-01** : `directe` — fibre T700S est le standard modulus le plus courant en
  prépreg accessible (Easy Composites, R&G le distribuent), directement transposable à une lame
  fabriquée maison
- **confiance** : haute — fiche constructeur, valeurs normalisées ASTM lues directement
- **détail** : Masse volumique composite non publiée directement par Toray ; estimée par règle
  des mélanges `rho_c ≈ Vf·rho_f + (1-Vf)·rho_m` avec résine époxy ≈ 1.2 g/cm³ → **≈ 1.56 g/cm³**
  à 60 % Vf — **estimation, pas une valeur mesurée**, à corriger si une fiche composite directe
  est trouvée. Figure de mérite calculée en flexion :
  `FM = sigma_flex² / (2·E_flex·rho) = (1690e6)² / (2·120e9·1560) ≈ 7 630 J/kg`.
- **contredit** : —

### E-FAB-002 — Toray T800H, fibre de carbone intermediate modulus, fiche technique constructeur
- **quoi** : `fournisseur` (fiche technique matériau)
- **origine** : Toray Composite Materials America
- **url** : https://www.toraycma.com/wp-content/uploads/T800H-Data-Sheet.pdf
- **archive** : `sources/FAB-002_toray-t800h-datasheet_2020.pdf` — consulté le 2026-09-21
- **chiffres — revendication constructeur, ASTM cité** : fibre seule : résistance à la traction
  **5 490 MPa**, module de traction **294 GPa**, déformation à rupture **1.9 %**, masse volumique
  **1.81 g/cm³**. **Composite UD à 60 % Vf, cuit 130 °C époxy #2592** : résistance à la traction
  **2 920 MPa**, module de traction **168 GPa**, résistance à la **flexion 1 710 MPa**, module de
  flexion **147 GPa**, résistance en compression **1 550 MPa**.
- **prix** : `NOT DOCUMENTED` sur cette fiche
- **applicabilité DASH-01** : `directe` — comparaison directe avec `E-FAB-001` (même fabricant,
  même protocole, même matrice), c'est le couple de données le plus propre du corpus pour trancher
  standard modulus vs intermediate modulus sur un critère de ressort
- **confiance** : haute — fiche constructeur, ASTM
- **détail** : Masse volumique composite estimée par règle des mélanges (fibre 1.81 g/cm³) →
  **≈ 1.57 g/cm³** à 60 % Vf, **estimation**. Figure de mérite en flexion :
  `FM = (1710e6)² / (2·147e9·1570) ≈ 6 350 J/kg`. **Résultat contre-intuitif n°1** : T800H (IM,
  plus cher, plus raide) a une figure de mérite **inférieure** à T700S (SM, moins cher) — 6 350
  contre 7 630 J/kg, soit **−17 %**. Le module de flexion plus élevé de l'IM (147 vs 120 GPa)
  n'est pas compensé par le gain de résistance en flexion (+1.2 % seulement, 1710 vs 1690 MPa) :
  augmenter `E` sans augmenter `sigma_f` proportionnellement pénalise directement `FM`. Pour un
  ressort à lame, **le carbone standard modulus bat le carbone intermediate/high modulus**, à
  méthodologie constante.
- **contredit** : —

### E-FAB-003 — Brevet US 5,869,178 (University of North Carolina at Chapel Hill), profils pultrudés S-2 Glass et E-Glass — données comparatives
- **quoi** : `publication` (brevet)
- **origine** : University of North Carolina at Chapel Hill (inventeur Richard Petersen),
  US 5,869,178, délivré 1999 — application orthodontique (fil d'arc dentaire pultrudé) ; cité ici
  uniquement pour ses données matériaux comparatives S-2/E-glass pultrudées à fraction volumique
  contrôlée, obtenues au même protocole d'essai interne
  [correction `factcheck.md` E-FCK-001 : « Bruce Industries/InVisalign-adjacent » n'apparaît nulle
  part dans le brevet]
- **url** : https://patents.google.com/patent/US5869178A/en
- **archive** : `sources/FAB-008_uspto-patent5869178-pultruded-s2-eglass_1999.pdf` (version USPTO,
  **image scannée, texte non extractible** — échec partiel documenté) ;
  `sources/FAB-008b_google-patents-us5869178_1999.html` (version Google Patents, **OCR exploité
  avec succès**, texte extrait) — consultés le 2026-09-21
- **chiffres — revendication du brevet, essais internes non revus par un tiers, mais protocole
  identique pour les deux fibres (comparaison directe valide)** : profils pultrudés, résine
  méthacrylate, fraction volumique de fibre variable :
  - **S-2 Glass**, 33 % Vf : résistance à la traction **1.4 GPa**, module de flexion **20 GPa** ;
    79 % Vf : résistance à la traction **2.6 GPa**, module de flexion **56 GPa** ; **66 % Vf**
    (point explicitement cité) : résistance à la traction **≈2.4 GPa** (« about 3.5×10⁵ psi »,
    valeur **lue**, pas interpolée), module de flexion **60 GPa** (supérieur au point à 79 %,
    signalé par les auteurs comme non monotone — anomalie relevée dans le texte lui-même)
  - **E-Glass**, 33 % Vf : résistance à la traction **0.77 GPa**, module de flexion **17 GPa** ;
    79 % Vf : résistance à la traction **1.3 GPa**, module de flexion **43 GPa** ; 66 % Vf :
    module de flexion **45 GPa**, résistance non donnée à ce point (interpolation nécessaire)
- **prix** : sans objet
- **applicabilité DASH-01** : `analogique` — données matériau transposables au dimensionnement
  d'une lame, mais mesurées sur des profils cylindriques pultrudés (application orthodontique),
  pas sur des stratifiés plats de section rectangulaire type lame de pied
- **confiance** : moyenne — brevet daté (1999), essais internes non revus par un tiers ; résistance
  du S-2 à 66 % Vf est une valeur **lue**, celle de l'E-Glass reste **interpolée**
- **détail** : Résistance à 66 % Vf : S-2 Glass **2.4 GPa (lue dans le brevet)**, E-Glass ≈
  **1.15 GPa (interpolée linéairement entre 33 % et 79 %, non lue directement)**. Masse volumique
  estimée par règle des mélanges (fibre S-2 : 2.46 g/cm³, E-Glass : 2.58 g/cm³, résine 1.2 g/cm³) :
  S-2 ≈ **2.03 g/cm³**, E-Glass ≈ **2.11 g/cm³** à 66 % Vf. **Figure de mérite (approximation :
  résistance à la traction appariée au module de flexion, le brevet ne fournissant pas les deux
  dans le même mode de sollicitation)** : S-2 Glass `FM = (2.4e9)²/(2·60e9·2030) ≈ 23 600 J/kg`
  [corrigé depuis 21 000 J/kg, `factcheck.md` E-FCK-002 : la résistance S-2 à 66 % Vf est lue,
  pas interpolée] ; E-Glass `FM = (1.15e9)²/(2·45e9·2110) ≈ 6 960 J/kg`.
- **contredit** : —

### E-FAB-004 — AGY S2 Glass Yarn, fiche produit — propriétés qualitatives du S-2 Glass en fibre
- **quoi** : `fournisseur` (fiche produit)
- **origine** : AGY (Aiken, Caroline du Sud, USA), fabricant de fibre S-2 Glass
- **url** : https://www.agy.com/wp-content/uploads/2025/01/AGY_Yarn_SS_v7.pdf
- **archive** : `sources/FAB-004_agy-s2glass-yarn-datasheet_2025.pdf` — consulté le 2026-09-21
- **chiffres** : revendication constructeur qualitative (pas de tableau numérique de propriétés
  composites sur cette fiche produit précise, contrairement aux fiches Toray) : S-2 Glass annoncé
  **30 % plus résistant et 15 % plus rigide** que le verre E à fraction volumique égale, **34 %**
  plus de rigidité en flexion que le verre conventionnel, **meilleure tolérance aux dommages** et
  résistance à la fatigue revendiquée supérieure au carbone et à l'aramide. Point au chapitre
  fatigue/tolérance aux dommages : diamètre de filament ≈ 9 µm, point de ramollissement 1056 °C.
- **prix** : `NOT DOCUMENTED` — fiche technique, pas commerciale
- **applicabilité DASH-01** : `analogique` — confirme qualitativement (fabricant du matériau,
  donc source intéressée) l'orientation de `E-FAB-003` : le S-2 Glass a un avantage structurel
  revendiqué sur le verre E. **Correction `factcheck.md` E-FCK-010** : `E-FAB-003` n'est **pas**
  une mesure tierce — c'est un brevet à essais internes non revus par un tiers (déposant UNC
  Chapel Hill). Les deux seules sources du corpus sur le S-2 Glass sont donc **intéressées**
  (fabricant AGY ici + déposant de brevet), **aucune mesure tierce du S-2 dans ce catalogue**
- **confiance** : basse — fiche produit du fabricant, revendications non chiffrées par un tiers,
  et la « corroboration » annoncée par `E-FAB-003` n'est pas indépendante (corrigé depuis
  basse-moyenne, `factcheck.md` E-FCK-010)
- **détail** : Usages cités incluant explicitement des applications sportives à haute
  restitution d'énergie : « snowboards, skis, and sails » (liage 493) — confirmation que le S-2
  Glass est déjà employé industriellement dans des lames élastiques sportives comparables
  (planches de snowboard = poutres composites en flexion cyclique), pas seulement en aérospatial.
- **contredit** : —

### E-FAB-005 — Kevlar 49 / Kevlar 29 (aramide), fiche produit Fiber-Line — propriétés fibre seule
- **quoi** : `fournisseur` (fiche produit, revendeur/transformateur de fibre DuPont)
- **origine** : Fiber-Line LLC (USA), distributeur/processeur de fibres hautes performances,
  fibre Kevlar® fabriquée par DuPont
- **url** : https://www.fiber-line.com/uploads/pdf%20US/fl.us.datasheet-kevlar-para-aramid.pdf
- **archive** : `sources/FAB-005_fiberline-kevlar-para-aramid-datasheet_2026.pdf` — consulté le
  2026-09-21. Tentative complémentaire d'archivage de la fiche technique DuPont d'origine
  **ÉCHEC** : `sources/FAB-005b_dupont-kevlar-technical-guide_2019.pdf` redirige (HTTP 301) vers
  un domaine sans rapport (arclin.com) — le document DuPont original semble avoir été retiré ou
  déplacé ; non recontourné (à retenter via `web.archive.org`)
- **chiffres** — fibre seule, unités du fabricant (g/denier), **pas directement en MPa/GPa sur
  cette fiche** : Kevlar standard modulus (T-29) ténacité à rupture **23.0 g/d**, module de
  traction **555 g/d**, élongation à rupture **3.5 %**, densité **1.44**. Kevlar high modulus
  (T-49) ténacité **23.6 g/d**, module **885 g/d**, élongation **2.5 %**, densité **1.44**.
  Conversion en unités SI **non effectuée directement depuis cette fiche** (nécessite le titre en
  tex du produit exact, non spécifié ici) — valeurs largement citées dans la littérature
  d'ingénierie composite pour Kevlar 49 (non re-vérifiées sur une fiche primaire en MPa/GPa dans
  cette vague) : résistance à la traction fibre ≈ **3 000–3 620 MPa**, module ≈ **112–131 GPa**,
  densité **1.44 g/cm³** — **confiance basse sur cette conversion**, à traiter comme ordre de
  grandeur, pas comme valeur de calcul.
- **prix** : `NOT DOCUMENTED`
- **applicabilité DASH-01** : `analogique` — aucune donnée composite (stratifié cuit) trouvée
  pour Kevlar 49/époxy en flexion dans cette vague ; **NOT DOCUMENTED pour le calcul de FM en
  composite** — seule la fibre sèche est documentée ici. À chercher : fiche Hexcel ou DuPont
  composite Kevlar 49/époxy UD (`NOT DOCUMENTED`, piste ouverte)
- **confiance** : basse pour toute valeur composite (absente), moyenne pour les valeurs fibre
- **détail** : L'aramide n'a **pas** pu être positionné quantitativement dans le calcul de figure
  de mérite composite de ce catalogue, faute de données composites en flexion trouvées et
  archivées — c'est un résultat en soi : **cherché, incomplet**, à corriger dans une vague
  ultérieure via une fiche Hexcel HexPly ou un fournisseur de prepreg aramide (R&G en propose,
  `E-FAB-014`, mais sans fiche de propriétés composite cuites archivée ici).
- **contredit** : —

### E-FAB-006 — Naito (2022), *Static and fatigue tensile properties of carbon/glass hybrid fiber-reinforced epoxy composites*, Scientific Reports 12:6298
- **quoi** : `publication`
- **origine** : Kimiyoshi Naito, National Institute for Materials Science (NIMS), Japon, 2022
- **url** : https://doi.org/10.1038/s41598-022-10245-5 (Nature Scientific Reports, Open Access)
- **archive** : `sources/FAB-007_naito2022-carbon-glass-hybrid-fatigue_scirep.html` — consulté le
  2026-09-21
- **chiffres — MESURÉ**, essais de traction statique et fatigue sur éprouvettes UD réelles :
  - Composite carbone pur (IMS60/époxy, intermediate modulus, **Vf 56.7 %**) : résistance à la
    traction **3 023 ± 168 MPa**, module de traction **159 ± 2 GPa**
  - Composite verre pur (E-glass/époxy, **Vf 48.7 %**, fraction volumique non appariée à celle du
    carbone — comparaison à Vf différents, limite méthodologique reconnue) : résistance à la
    traction **1 109 ± 89 MPa**, module de traction **38 ± 1 GPa**
  - **Fatigue (loi de puissance, contrainte max vs cycles à rupture)** : le composite carbone
    conserve une résistance en fatigue **2 à 4 fois supérieure** à celle du composite verre pour un
    même nombre de cycles (citation directe des auteurs)
  - **Correction `factcheck.md` E-FCK-003** : le résultat « l'ajout de carbone à un composite
    verre en hybride n'a pas reproduit l'effet de renforcement hybride » décrit en réalité
    **Wu et al. 2010**, cité en introduction par Naito, pas la conclusion propre de Naito. La
    conclusion réelle de Naito est l'**inverse** : « the static tensile strengths […] for the
    HFRP specimens were higher than those for the mono CFRP and GFRP specimens » — les stratifiés
    **hybrides dominent les deux monomatériaux** en résistance statique
- **prix** : sans objet
- **applicabilité DASH-01** : `analogique` — c'est la seule source de ce catalogue avec des
  courbes de fatigue S-N mesurées et comparées entre carbone et verre au même protocole
- **confiance** : haute — source primaire, revue par les pairs, Open Access, données lues
  directement via extraction du texte intégral
- **détail** : **Résultat contre-intuitif n°2, qui nuance directement l'axe verre de ce
  catalogue** : en traction pure et en fatigue en traction, le carbone (IM, 159 GPa) domine
  largement le verre E sur cette étude précise — figure de mérite en traction :
  `FM_carbone ≈ (3023e6)²/(2·159e9·1535) ≈ 18 700 J/kg` contre
  `FM_verre-E ≈ (1109e6)²/(2·38e9·1873) ≈ 8 640 J/kg` (densités composites estimées par règle des
  mélanges, `NOT DOCUMENTED` directement dans la source). **Ce résultat contredit l'ordre obtenu
  en flexion avec `E-FAB-001`/`E-FAB-003` (où le S-2 Glass domine)** — voir `CONTRADICTIONS.md`
  X-FAB-001 : le classement carbone/verre dépend fortement du **mode de sollicitation**
  (traction pure ici, flexion dans les autres sources) et du **grade de verre** (E-glass ici,
  S-2 Glass dans `E-FAB-003`, qui a une résistance ≈ 2× supérieure à E-glass à Vf comparable).
- **contredit** : `CONTRADICTIONS.md` X-FAB-001 (vs `E-FAB-001`/`E-FAB-003`, classement inversé
  selon mode de sollicitation et grade de verre)

### E-FAB-007 — Synthèse : figure de mérite matériau, conclusion explicite carbone-ou-verre
- **quoi** : `modèle` (synthèse propre à cette campagne, pas une source externe)
- **origine** : calcul dérivé de `E-FAB-001` à `E-FAB-006` ci-dessus
- **url** : sans objet
- **archive** : sans objet (entrée de synthèse)
- **chiffres** — tableau récapitulatif `FM = sigma_f²/(2·E·rho)`, toutes densités composites
  **estimées par règle des mélanges sauf mention contraire**, donc à confirmer par une mesure
  directe avant tout dimensionnement final :

  | matériau | sollicitation | sigma_f | E | rho (estimé) | FM (J/kg) | source |
  |---|---|---|---|---|---|---|
  | carbone SM (T700S) | flexion | 1690 MPa | 120 GPa | 1560 kg/m³ | ≈7 630 | `E-FAB-001` |
  | carbone IM (T800H) | flexion | 1710 MPa | 147 GPa | 1570 kg/m³ | ≈6 350 | `E-FAB-002` |
  | verre E (66 % Vf) | traction/flexion mixte | 1150 MPa (interpolé) | 45 GPa | 2110 kg/m³ | ≈6 960 | `E-FAB-003` |
  | verre S-2 (66 % Vf) | traction/flexion mixte | 2400 MPa (lu) | 60 GPa | 2030 kg/m³ | ≈23 600 | `E-FAB-003` |
  | carbone IM (Naito) | traction pure | 3023 MPa | 159 GPa | 1535 kg/m³ | ≈18 700 | `E-FAB-006` |
  | verre E (Naito) | traction pure | 1109 MPa | 38 GPa | 1873 kg/m³ | ≈8 640 | `E-FAB-006` |
  | aramide (Kevlar 49) | `NOT DOCUMENTED` composite | — | — | — | `NOT DOCUMENTED` | `E-FAB-005` |

- **prix** : sans objet
- **applicabilité DASH-01** : `directe` — c'est le résultat que le mandat de cette vague impose
  d'établir avant toute recommandation de matière pour une lame DASH-01
- **confiance** : moyenne, avec réserve explicite — le calcul lui-même est correct et transparent,
  mais **la meilleure FM du tableau (S-2 Glass) repose sur deux sources intéressées et aucune
  mesure tierce du S-2** dans ce corpus (fiche fabricant AGY `E-FAB-004` + essais internes de
  brevet `E-FAB-003`, tous deux non revus par un tiers, `factcheck.md` E-FCK-010) ; les densités
  composites restent **estimées** (pas mesurées) ; **ne pas propager les valeurs de `FM` comme
  des mesures**, ce sont des ordres de grandeur dérivés
- **détail** : **Conclusion explicite, telle qu'exigée par le mandat** : sur les données
  rassemblées dans cette vague, **le verre S-2 a la figure de mérite la plus élevée de tout le
  jeu de données** (≈23 600 J/kg [corrigé depuis 21 000, `factcheck.md` E-FCK-002], environ 3×
  le carbone standard modulus en flexion), ce qui **confirme** l'hypothèse contre-intuitive posée
  par le brief — mais avec trois réserves importantes qui empêchent une recommandation binaire
  simple :
  1. **Le classement s'inverse en traction pure** (`E-FAB-006`) : sur des données mesurées par un
     tiers indépendant, le carbone IM domine largement le verre E en traction ET en fatigue en
     traction (2 à 4×) — Naito et al. concluent d'ailleurs que **les stratifiés hybrides dominent
     les deux monomatériaux** en résistance statique, pas qu'un composite verre perd son effet de
     renforcement en hybride (correction `factcheck.md` E-FCK-003, la phrase précédente décrivait
     en fait Wu et al. 2010, cité en introduction de Naito, pas la conclusion propre de Naito).
     Une lame travaille principalement en flexion (voir note de méthode en tête de section), donc
     le résultat flexion (`E-FAB-001`/`E-FAB-003`) est plus directement pertinent — mais aucune
     source de ce catalogue ne fournit une comparaison carbone/verre en **flexion** avec un
     protocole unique et des Vf appariés comme `E-FAB-006` le fait en traction. C'est un trou du
     corpus, pas une conclusion établie au niveau de rigueur du reste du mandat.
  1b. **Aucune mesure tierce du S-2** : les deux seules sources du corpus sur ce matériau sont
     une fiche fabricant et un brevet à essais internes — voir réserve en tête d'entrée.
  2. **La figure de mérite est un critère de résistance/énergie, pas de raideur.** Un verre à
     module de flexion 45–60 GPa contre 120–147 GPa pour le carbone nécessite une lame **2 à 3×
     plus épaisse** pour la même raideur en flexion (raideur ∝ E·I) — donc plus de matière, plus
     de masse, à raideur cible fixée. La figure de mérite favorise le verre pour **stocker
     l'énergie sans casser**, pas pour **atteindre une raideur donnée au poids le plus faible**
     (c'est le critère inverse, `E/rho`, où le carbone standard modulus l'emporte largement :
     120e9/1560 ≈ 77 vs 45e9/2110 ≈ 21 pour le verre E, 60e9/2030 ≈ 30 pour le S-2). **Le choix
     dépend donc de la variable de conception dominante** : si DASH-01 est limité par la
     résistance à rupture (marge de sécurité, chocs), le verre S-2 ou un hybride carbone/verre
     (`E-PAR-022`, brevet Össur, +34 % de force à rupture pour une raideur globale comparable)
     est mieux fondé ; si DASH-01 est limité par l'encombrement/la masse à raideur fixée, le
     carbone standard modulus l'emporte. **Cette campagne ne tranche pas laquelle des deux
     contraintes domine pour DASH-01** — c'est une question pour l'agent `MOD` et pour le rapport
     final, pas pour ce catalogue.
- **contredit** : —



---

## 2. Comment les vraies lames sont fabriquées — brevets et séquences de drapage réelles

### E-FAB-008 — Brevet US 4,822,363 (Van Phillips), *Modular Composite Prosthetic Foot and Leg* — le brevet fondateur de la lame moderne
- **quoi** : `publication` (brevet)
- **origine** : Van L. Phillips, déposé (continuation) fin des années 1980, délivré 1989 —
  brevet fondateur du Flex-Foot, ensuite racheté par Össur en 2000
- **url** : https://patents.google.com/patent/US4822363
- **archive** : `sources/FAB-009_google-patents-us4822363-van-phillips-flexfoot_1989.html` —
  consulté le 2026-09-21
- **chiffres — divulgué publiquement dans le corps du brevet, revendication du déposant, pas une
  mesure tierce** :
  - **Empilement réel documenté** : « normally 70 plies of graphite filaments of a thickness of
    0.005 inches each to achieve a total thickness of 0.350 inches for the pylon » — soit **70
    plis de 0.127 mm chacun pour 8.9 mm d'épaisseur totale** au pylône
  - **5 modules de raideur par tranche de masse utilisateur** : catégories 1 à 5 couvrant
    100–125, 125–150, 150–175, 175–200, 200–225 lb (≈45–102 kg), chaque module ≈**0.025–0.030
    pouce (0.64–0.76 mm) plus épais** que le précédent — **c'est la première trace documentée
    dans ce corpus du principe « raideur par épaisseur de pli additionnelle », toujours utilisé
    aujourd'hui (Ottobock SPR-1 à SPR-5, `E-PRD-001`, même logique de catégories)**
  - **Séquence de drapage explicite** : « longitudinal orientation of the central portion of the
    pylon and angular orientation at the edges of the pylon », continue du pylône à travers le
    talon jusqu'au pied — fibres à 0° au centre (reprise du moment de flexion), fibres orientées
    en angle sur les bords (reprise du cisaillement/torsion et confinement du délaminage)
  - **Profil d'épaisseur effilé explicite** : « the taper in thickness from the thicker region to
    the thinner region provides a less compliant structure in the regions of higher bending
    moments » — le brevet donne la justification mécanique du taper : moins de matière où le
    moment est faible, plus de matière où le moment est fort, pour répartir la déflexion sur une
    plus grande longueur plutôt que la concentrer
- **prix** : sans objet
- **applicabilité DASH-01** : `analogique` — c'est la recette de fabrication la plus détaillée et
  la plus ancienne du corpus, directement transposable en méthode (épaisseur par pli, orientation
  0°/angulaire, taper) même si les cotes (8.9 mm, 70 plis) sont dimensionnées pour un adulte
- **confiance** : haute — texte de brevet lu intégralement, cohérent avec la pratique composite
  standard (spar cap 0° + edge reinforcement, classique en poutres composites)
- **détail** : Le brevet précise aussi une distinction structurelle intéressante : le talon
  (« heel portion ») est une pièce **séparée**, boulonnée/fixée à la partie avant-pied, disponible
  en plusieurs modules de raideur indépendants du pylône — un talon interchangeable pour ajuster
  la sensation sans refaire toute la lame, principe qu'on retrouve identique dans le
  « PowerSpring » interchangeable de Freedom Innovations (`E-PAR-015`) documenté par la vague A.
  Matrice : résine époxy, fibre carbone/graphite exclusivement (pas de mention de verre — le
  brevet précède de ~25 ans le brevet hybride Össur `E-PAR-022`, ce qui situe historiquement
  quand l'industrie est passée du carbone pur à l'hybride carbone/verre).
- **contredit** : —

### E-FAB-009 — Hackaday, *Bladerunners And The Mother Of Invention* (2026) — récit du processus itératif de fabrication de Van Phillips
- **quoi** : `publication` (article technique grand public, synthèse secondaire)
- **origine** : Hackaday.com, article du 13 août 2026, auteur non individualisé dans l'extrait lu
- **url** : https://hackaday.com/2026/08/13/bladerunners-and-the-mother-of-invention/
- **archive** : `sources/FAB-011_hackaday-bladerunners-mother-of-invention_2026.html` — consulté
  le 2026-09-21
- **chiffres** : aucun chiffre technique nouveau (article de synthèse narrative) — pas de valeur
  numérique indépendante de `E-FAB-008`
- **prix** : sans objet
- **applicabilité DASH-01** : `analogique` — utile pour le **processus**, pas pour les cotes
- **confiance** : moyenne — synthèse journalistique technique (Hackaday, lectorat ingénieur/maker,
  généralement fiable sur les faits techniques vérifiables) mais secondaire, pas une source
  primaire ; recoupée avec `E-FAB-008` sur les faits vérifiables (rachat par Össur en 2000, litige
  Pistorius 2008), cohérente
- **détail** :
  Point le plus utile de cet article pour la question « reproductible par un étudiant » : il
  documente explicitement que Phillips **a testé les prototypes sur lui-même** et que **les
  premiers essais ont cassé** avant que le drapage et la géométrie tiennent — citation
  paraphrasée : « a prosthetic foot spends every waking hour of its owner's life under cyclic
  load — tens of thousands of flex cycles a week [...] get the fiber layup or resin choice wrong,
  and you don't get a gentle failure; you get delamination or a sudden snap ». L'article insiste
  sur le fait que le choix du drapage/de la résine n'était pas une optimisation académique mais
  un processus d'**itération empirique par essai-échec physique**, cohérent avec ce que documente
  la section précédents amateurs ci-dessous (aucun amateur trouvé dans ce catalogue ne rapporte
  de cycles de fatigue mesurés — même le fondateur du domaine a procédé par essai-échec, pas par
  calcul prédictif a priori).
- **contredit** : —

---

## 3. L'interface pied-lame — mode de ruine numéro un

### E-FAB-010 — Brevet US 2013/0144403 A1 (Össur hf.), *Prosthetic Foot with Dual Foot Blades and Vertically Offset Toe* — adaptateur collé sans perçage
- **quoi** : `publication` (brevet, demande publiée)
- **origine** : Christophe Lecomte, Vilhjalmur Freyr Jónsson, Maria Gudrun Sveinbjornsdottir,
  Benedikt Skulason — cessionnaire Össur hf. — priorité et dépôt 2011-12-01, publication
  2013-06-06. **Même co-inventeur (Christophe Lecomte) que le brevet hybride carbone/verre
  `E-PAR-022`** — signe que c'est la même équipe R&D Össur qui traite matériau et interface.
- **url** : https://patents.google.com/patent/US20130144403
- **archive** :
  `sources/FAB-010_google-patents-us20130144403-dual-blade-no-holes_2013.html` — consulté le
  2026-09-21
- **chiffres — divulgué publiquement, revendication du déposant** : adaptateur métallique
  monolithique avec cavité interne, le pied composite est inséré dans la cavité et fixé par un
  **matériau durcissable injecté (résine époxy typiquement)** via des trous d'injection percés
  dans l'**adaptateur métallique** (pas dans le composite). `NOT DOCUMENTED` : cotes exactes de
  la cavité, temps de durcissement, résistance de l'assemblage collé (aucune valeur chiffrée dans
  l'extrait lu)
- **prix** : sans objet
- **applicabilité DASH-01** : `analogique` — **c'est la réponse directe à la question interface
  du mandat**, écrite noir sur blanc par le fabricant leader du secteur
- **confiance** : haute — texte de brevet lu, citation directe reproduite ci-dessous
- **détail** :
  **Citation verbatim, directement exploitable pour DASH-01** : « adapter 300 advantageously does
  not require holes to be drilled into the attachment portion of the prosthetic foot. As drilling
  such holes may weaken the prosthetic foot, the use of the adapter 300 and curable material helps
  preserve the strength of the prosthetic foot for more long-term use. » Le brevet **nomme
  explicitement** le risque que le mandat de cette vague demande de documenter : percer un trou
  dans un stratifié mince en zone de moment élevé affaiblit la pièce, et la solution retenue par
  Össur pour l'éviter est un **collage en cavité** (adaptateur métallique creux, résine
  structurale injectée), pas un boulonnage traversant. Alternative mentionnée dans le même
  paragraphe que ce brevet cherche à améliorer : « bolts and washers conventionally... » —
  fixation boulonnée classique, présentée comme la méthode standard antérieure, avec ses
  inconvénients (masse des boulons/rondelles, affaiblissement local) que le brevet cherche à
  éviter. Recoupement avec la vague A : `E-PRD-019` (Freedom Innovations Defender) mentionne une
  « fixation pyramide pédiatrique intégrée **sans trous de boulon en avant-pied (brevet)** » —
  cohérent avec ce brevet Össur : c'est une convention de conception partagée par au moins deux
  fabricants concurrents, pas une bizarrerie isolée.
- **contredit** : —

### E-FAB-011 — Littérature composite générique — concentration de contrainte au trou dans un stratifié, ce qu'il ne faut jamais faire
- **quoi** : `modèle` (principe d'ingénierie composite établi, pas une source unique)
- **origine** : théorie des plaques trouées en composite (facteur de concentration de contrainte
  `Kt`), principe standard enseigné en conception structures composites (ex. Niu, *Composite
  Airframe Structures* ; Tsai, *Composites Design*) — pas une publication unique archivée dans
  cette vague, **connaissance générale du domaine, étiquetée comme telle**
- **url** : sans objet (pas de source unique)
- **archive** : sans objet
- **chiffres** : pour un trou circulaire dans une plaque UD orthotrope infinie chargée en
  traction/flexion dans l'axe des fibres, le facteur de concentration de contrainte au bord du
  trou est **typiquement `Kt ≈ 3` à `Kt ≈ 6–8`** selon le ratio `E_x/E_y` du stratifié (bien
  au-dessus du `Kt = 3` isotrope classique pour une plaque métallique trouée) — **ordre de
  grandeur de connaissance générale, non spécifique à une lame de pied, pas vérifié par calcul
  dans cette vague**
- **prix** : sans objet
- **applicabilité DASH-01** : `directe` — c'est la justification mécanique de la règle citée par
  le mandat : **un trou unique dans un stratifié UD mince, en zone de moment de flexion maximal
  (le pied de poutre d'une lame de course), est le point de départ le plus probable d'une rupture
  prématurée**, précisément parce que la rigidité directionnelle élevée d'un stratifié UD carbone
  concentre la contrainte bien plus qu'un métal isotrope équivalent autour d'une discontinuité
- **confiance** : haute pour le principe général (connaissance établie du domaine composite),
  **NOT DOCUMENTED pour une valeur `Kt` calculée spécifiquement pour la géométrie d'une lame
  DASH-01** — à calculer par l'agent `MOD` ou en atelier avant tout perçage réel
- **détail** :
  Combiné à `E-FAB-010` (Össur évite explicitement le perçage du composite) et à `E-ROB-010`
  (Cassie, lames fibre de verre talon/tibia, articulations de lame traitées comme liaisons
  rigides dans le modèle — donc conçues pour éviter la zone de flexion maximale à l'interface),
  ce catalogue converge vers une règle de conception simple et répétée par plusieurs sources
  indépendantes : **la reprise d'effort à l'interface pied-lame doit se faire par géométrie
  (cavité, pince, épaississement local, bourrage de matière) ou par collage structural, jamais
  par un perçage simple dans la zone de section la plus sollicitée.** Alternatives documentées
  dans ce corpus : adaptateur pyramide standard laminé/collé en pied de lame épaissi (Ottobock
  1E90/1E93, `E-PRD-001`/`E-PRD-026`, zone d'épaississement visible sur les IFU) ; pince tubulaire
  autour d'un pylône rond (Van Phillips, `E-FAB-008`, le pylône lui-même est la pièce porteuse,
  pas percée) ; cavité collée (Össur, `E-FAB-010`) ; boulonnage **hors** zone de moment maximal,
  dans une zone d'épaississement dédiée et renforcée localement (bourrage de tissu supplémentaire
  autour du trou, pratique standard en réparation composite aéronautique, non vérifiée sur une
  lame de pied spécifiquement dans cette vague).
- **contredit** : —

---

## 4. Voies de réalisation — chiffrées

### E-FAB-012 — Suter Kunststoffe AG (swiss-composite.ch) — plaques carbone prepreg pré-cuites, prix catalogue lus
- **quoi** : `fournisseur`
- **origine** : Suter Kunststoffe AG, Fraubrunnen (Berne, Suisse) — fournisseur suisse de
  matériaux composites, boutique en ligne `shop.swiss-composite.ch`
- **url** : https://shop.swiss-composite.ch/pi.php/Halbfabrikate/Plattenmaterial/CFK-Prepreg-Platten/Carbon-Prepreg-Platten-2mm.html
- **archive** : `sources/FAB-012_swiss-composite-carbon-prepreg-plate-2mm_2026.html` — consulté le
  2026-09-21
- **chiffres/prix — prix catalogue lu**, TVA suisse incluse, plaque carbone (tissu HT carbone
  imprégné époxy, pré-cuite en usine, épaisseur 2.0 mm) :
  - 340×150 mm : **CHF 42.90**
  - 340×300 mm : **CHF 85.75**
  - 1000×1000 mm : **CHF 756.30**
  Existe aussi en 1.5 mm (référence voisine, prix non extrait ici). Accessoires listés sur la
  même boutique : masque de protection 3M 7000 **CHF 50.30**, disque de tronçonnage/fraise
  **CHF 5.35**. Découpe sur mesure proposée sur devis (« Anfrage », fichier de découpe DXF/STEP/
  DWG requis) — **prix de découpe `NOT DOCUMENTED`**, sur devis uniquement.
- **applicabilité DASH-01** : `directe` — c'est la voie « découpe dans du plat composite du
  commerce » la plus concrète et la plus proche géographiquement de l'EPFL trouvée dans cette
  vague. Une lame de 340×150 mm en 2 mm à **CHF 42.90** entre largement dans le budget de
  500 CHF (`00_BRIEF_SOTA.md` §5), avec de la marge pour plusieurs itérations d'essai-erreur
  (cohérent avec le processus documenté par `E-FAB-009`)
- **confiance** : haute — prix lus directement sur la page produit archivée (référence article,
  dimensions, prix TVA incluse tous visibles dans le HTML)
- **détail** : Une plaque plate pré-cuite (pas un drapage sur mesure) donne un stratifié
  quasi-isotrope ou orienté selon le tissu choisi (le nom « CFK-Prepreg-Platten » ne précise pas
  l'orientation exacte dans l'extrait lu — à vérifier sur la fiche technique produit liée avant
  achat) — **ce n'est pas un drapage optimisé taper/0° comme `E-FAB-008`**, donc une lame
  découpée dans une plaque plate n'aura pas le profil d'épaisseur effilé ni l'orientation
  longitudinale dédiée d'une vraie lame commerciale, sauf à empiler/coller plusieurs découpes ou
  à commander un drapage sur mesure (voir `E-FAB-019` sous-traitance).
- **contredit** : —

### E-FAB-013 — Easy Composites (UK) — kit prepreg carbone four domestique, prix catalogue lus
- **quoi** : `fournisseur`
- **origine** : Easy Composites Ltd (Stoke-on-Trent, Royaume-Uni)
- **url** : https://www.easycomposites.co.uk/prepreg-carbon-fibre-starter-kit
- **archive** : `sources/FAB-013_easycomposites-prepreg-carbon-starter-kit_2026.html` — consulté
  le 2026-09-21
- **chiffres/prix — prix catalogue lu**, hors TVA (GBP, livraison internationale annoncée par le
  fabricant sur la page d'accueil) :
  - **Prepreg Carbon Fibre Starter Kit : £192.50 ex. VAT** — kit complet incluant prepreg,
    consommables de mise sous vide, et instructions pour cuire des pièces prepreg **dans un four
    domestique** (pas un autoclave), pratique documentée séparément par le fabricant lui-même
    (« Making Prepreg Carbon Fibre Parts without an Industrial Oven »)
  - Option pompe à vide dédiée **EC4 Compact Composites Vacuum Pump : +£242.50**
  - Prepreg carbone seul, référence XC110 210 g/m² sergé 2×2 3K, largeur 1250 mm :
    **à partir de £42.77/m²**
  - Consommables cités : agent démoulant CR1 **à partir de £10.00**, mastic d'étanchéité moule
    S120 **à partir de £16.80**, gelcoat époxy haute température EG160 **à partir de £36.90/kg**
- **applicabilité DASH-01** : `directe` — c'est la voie « drapage maison » la plus documentée et
  la moins chère en équipement de tout ce catalogue : **cuisson au four domestique**, pas besoin
  d'autoclave ni d'étuve industrielle, kit complet sous 200 £ (~220 CHF au 2026-09-21, ordre de
  grandeur, taux de change non figé) hors pompe à vide
- **confiance** : haute — prix lus directement sur la page produit
- **détail** : Cette voie répond directement à la question « procédé accessible à un étudiant
  avec un atelier universitaire » : four domestique + sac à vide + pompe (ou aspirateur d'atelier
  avec régulateur, moins cher que l'EC4 dédié) est l'équipement minimal, sans les contraintes
  d'accès et de coût horaire d'un autoclave industriel (comparer `E-FAB-021`/`E-FAB-022`, accès
  EPFL). Limite non chiffrée ici : la température de cuisson four domestique est plafonnée par le
  thermostat du four (typiquement 120–130 °C atteignable, cohérent avec la cuisson standard
  époxy 130 °C des fiches Toray `E-FAB-001`/`E-FAB-002`), mais la régularité de température d'un
  four domestique (pas de régulation de rampe/palier comme un four composite dédié) n'est pas
  documentée quantitativement sur cette page.
- **contredit** : —

### E-FAB-014 — R&G Faserverbundwerkstoffe (Allemagne) — gamme prepreg carbone, prix non accessibles cette vague
- **quoi** : `fournisseur`
- **origine** : R&G Faserverbundwerkstoffe GmbH (Waldenbuch, Allemagne)
- **url** : https://www.r-g.de/en/list/carbon-prepreg/
- **archive** : `sources/FAB-014_rg-carbon-prepreg-list_2026.html` — consulté le 2026-09-21
- **chiffres** : catalogue confirmé (page de liste produits carbone prepreg accessible et lue),
  gamme de tissus/prepreg carbone et technique de vide (« Vakuumtechnik ») confirmée présente
- **prix** : `NOT DOCUMENTED` — les prix ne sont pas présents dans le HTML statique récupéré par
  `curl` (probablement chargés par une requête JavaScript séparée, ou masqués sans compte
  connecté) ; recherche de motif `€` dans l'archive : aucune occurrence trouvée. Non recontourné
  cette vague (piste : `web.archive.org`, ou navigateur avec JS complet)
- **applicabilité DASH-01** : `analogique` — fournisseur confirmé exister et vendre le bon type de
  matière (prepreg carbone, consommables de mise sous vide, stockage à −18 °C mentionné dans les
  résultats de recherche), mais sans prix vérifié cette vague, il ne peut pas être comparé
  directement à `E-FAB-012`/`E-FAB-013`
- **confiance** : basse sur le prix (absent), haute sur l'existence du catalogue
- **détail** : R&G est un fournisseur allemand bien établi dans la littérature amateur composite
  européenne (mentionné dans de nombreux forums de construction de pièces auto/aéro amateur) —
  livraison vers la Suisse plausible mais frais de douane/port `NOT DOCUMENTED`. À comparer
  directement avec `E-FAB-012` (Suter Kunststoffe, déjà en Suisse, sans risque douanier) une fois
  les prix R&G obtenus.
- **contredit** : —

### E-FAB-015 — Impression 3D fibre continue (Markforged Onyx/Kevlar) — fatigue en flexion mesurée, résultat défavorable
- **quoi** : `publication`
- **origine** : A.D. Pertuz-Comas, J.G. Díaz, O.J. Meneses-Duran, N.Y. Niño-Álvarez,
  J. León-Becerra, *Polymers* (MDPI) 14(17):3586, 2022, « Flexural Fatigue in a Polymer Matrix
  Composite Material Reinforced with Continuous Kevlar Fibers Fabricated by Additive
  Manufacturing »
- **url** : https://doi.org/10.3390/polym14173586 ; résumé secondaire lu via PubMed
  (https://pubmed.ncbi.nlm.nih.gov/36080661/)
- **archive** : **ÉCHEC déclaré** — trois tentatives : `sources/FAB-015_pertuz-comas2022-kevlar-3dprint-flexural-fatigue_mdpi.html`
  (« Access Denied », pare-feu Akamai/edgesuite.net), `sources/FAB-015b_pubmed-pertuz-comas2022-kevlar-fatigue_2022.html`
  (page de challenge cookie JavaScript, contenu non extractible par `curl`),
  `sources/FAB-015c_doi-pertuz-comas2022-kevlar-fatigue_2022.html` (même blocage Akamai via le
  résolveur DOI) — les trois consultées le 2026-09-21, aucune n'a produit de texte exploitable.
  Chiffres ci-dessous obtenus via un résumé d'outil de recherche web, **non lus directement dans
  une source primaire archivée** — traités en conséquence avec confiance dégradée
- **chiffres — rapportés par un résumé de recherche tiers, pas lus dans le texte primaire, à
  vérifier avant tout usage engageant** : échantillons imprimés en fibre continue Kevlar (Fused
  Filament Fabrication, imprimante Markforged Mark Two®). Caractérisation statique : module de
  flexion **4.73 GPa**, résistance à la flexion **110 MPa**. Essais de fatigue en flexion à
  déplacement contrôlé, à 92.3 %, 88.5 %, 86.2 % et 84.7 % du déplacement de flexion statique à
  rupture : rupture en **15, 248, 460 et 711 cycles** respectivement. Analyse de faciès de
  rupture : rupture de fibre, arrachement de fibre, flambage de fibre, fissuration matricielle
  **et porosité matricielle** relevées comme mécanismes de dommage.
- **prix** : sans objet
- **applicabilité DASH-01** : `directe` — c'est exactement la question posée par le mandat
  (« ce qu'elle vaut réellement en fatigue »), avec une réponse chiffrée et défavorable
- **confiance** : **basse** — chiffres non lus dans le texte primaire (échec d'archivage triple),
  mais deux sources indépendantes de résumé (recherche directe + PubMed) convergent sur les mêmes
  valeurs, ce qui limite le risque d'invention pure ; à re-vérifier avant toute décision engageante
- **détail** : **Si ces chiffres se confirment**, ils sont accablants pour l'impression 3D fibre
  continue comme voie de fabrication d'une lame de course : module de flexion 4.73 GPa est **≈25×
  inférieur** à un composite carbone prepreg standard modulus classique (120 GPa, `E-FAB-001`),
  résistance en flexion 110 MPa est **≈15× inférieure** (1690 MPa, `E-FAB-001`), et surtout la
  **durée de vie en fatigue de quelques centaines de cycles seulement** à des niveaux de charge
  proches de la limite statique est incompatible avec l'usage visé (`E-FAB-009` : « tens of
  thousands of flex cycles a week » pour une prothèse de course réelle). La porosité matricielle
  relevée dans les faciès de rupture est cohérente avec le défaut connu du procédé FFF fibre
  continue (mauvaise consolidation inter-couches par rapport à un prepreg cuit sous pression). Ce
  résultat, **à confirmer par lecture directe de la source avant toute décision**, va dans le sens
  attendu par la littérature générale sur le sujet (résistance interlaminaire dégradée, citée par
  la recherche complémentaire mais non vérifiée ici) et donne une réponse défavorable et
  quantifiée à la question du mandat sur cette voie de fabrication.
- **contredit** : —

### E-FAB-016 — Détournement d'objets existants — skis, planches, branches d'arc
- **quoi** : `modèle` (synthèse de pistes trouvées dans le corpus, pas une source unique)
- **origine** : recoupement de `E-PRD-008` (Uukha Alpha, branches d'arc recurve carbone/verre
  70/30 %, vague A) et `E-FAB-004` (AGY, usages S-2 Glass cités explicitement : « snowboards,
  skis, and sails »)
- **url** : voir `E-PRD-008`
- **archive** : voir `sources/PRD-008_uukha-alpha-bogensportwelt_2026.html` (vague A, non
  re-téléchargé cette vague)
- **chiffres — repris de `E-PRD-008`, cité par son ID** : branche d'arc Uukha Alpha, 70 %
  carbone/30 % fibre de verre, technologie « Monolith Carbon » prepreg UD moulé CNC, **prix
  revendeur lu 475.00 EUR** (Bogensportwelt, vague A), délai jusqu'à 12 semaines en commande
  spéciale
- **prix** : voir `E-PRD-008` pour la branche d'arc ; pour un cœur de ski/snowboard découpé,
  `NOT DOCUMENTED` dans cette vague — cherché sur les catalogues de fabricants de cœurs de ski
  (ex. Voelkl, Salomon) sans trouver de vente au détail de plaques nues à un particulier ;
  l'AGY confirme l'usage de S-2 Glass dans ces produits mais ne vend pas au détail non plus
- **applicabilité DASH-01** : `analogique` — une branche d'arc recurve démontable (interface ILF
  standard, `E-PRD-008`) est un ressort à lame composite carbone/verre **prêt à l'emploi, non
  destiné à la flexion cyclique à la fréquence de course mais à un cycle lent d'armement/tir**,
  disponible en boutique de tir à l'arc sans fabrication ; principe intéressant comme exercice de
  conception ou comme source de matière première à recouper/redécouper, pas comme composant
  final directement transposable sans requalification en fatigue
- **confiance** : basse — cette entrée est une **piste de conception, pas un précédent vérifié**
  de détournement réussi d'un ski ou d'une branche d'arc en lame de robot dans ce corpus ;
  **cherché, aucun précédent amateur documenté de ce détournement spécifique trouvé** dans la
  section suivante non plus
- **détail** : Le rapprochement AGY (S-2 Glass utilisé dans les skis/snowboards, `E-FAB-004`) et
  Uukha (branches d'arc carbone/verre 70/30, `E-PRD-008`) confirme que l'industrie du sport
  élastique **emploie déjà couramment l'hybride carbone/verre** documenté par le brevet Össur
  (`E-PAR-022`) dans des objets non prothétiques largement disponibles — un axe de recherche
  matière premher de seconde main plausible mais non vérifié par une source qui donnerait un prix
  ou une source d'approvisionnement réelle pour un cœur de ski nu.
- **contredit** : —

### E-FAB-017 — Sous-traitance à un façonnier composite — Composiflex (`E-PRD-015`, vague A), pas de nouveau devis obtenu cette vague
[note `factcheck.md` E-FCK : reprise à l'identique de `E-PRD-015` sans donnée nouvelle, correctement
citée par ID donc pas de circularité, mais gonfle le décompte d'entrées — à traiter en synthèse
comme une reprise plutôt que comme une source distincte]
- **quoi** : `fournisseur` (reprise, complément)
- **origine** : Composiflex Inc. (USA), déjà catalogué en vague A sous `E-PRD-015`
- **url** : voir `E-PRD-015`
- **archive** : voir `sources/PRD-015_composiflex-flexply_2026.html` (vague A, non
  re-téléchargé)
- **chiffres** : repris de `E-PRD-015` — capacités hand lay-up, autoclave, infusion résine, RTM,
  moulage presse, enroulement filamentaire, usinage composite ; ressort sur mesure, raideur et
  forme personnalisables
- **prix** : `NOT DOCUMENTED` (déjà noté en vague A : sur devis uniquement) — **non recontourné
  cette vague, aucun devis réellement demandé ou obtenu** ; délai de fabrication également
  `NOT DOCUMENTED`
- **applicabilité DASH-01** : `analogique` — confirmé comme fournisseur industriel compétent pour
  un ressort composite sur mesure, mais **sans prix ni délai réels documentés**, cette voie reste
  la moins chiffrée des cinq voies de réalisation couvertes par ce mandat
- **confiance** : basse sur le coût/délai réel (absents), moyenne sur la compétence technique
  (catalogue de procédés confirmé)
- **détail** : **Cherché sans trouver** : un devis réel ou une fourchette de prix publique pour un
  ressort composite sur mesure de la taille d'une lame de pied auprès de Composiflex ou d'un
  façonnier équivalent européen (aucun trouvé en Suisse/UE spécifiquement dans cette vague — à
  chercher : Décision SA, Carbon Team, ou tout sous-traitant composite listé par le CCLAB EPFL,
  voir `E-FAB-025`). C'est un résultat en soi : **la sous-traitance est la voie la moins
  accessible à chiffrer sans contact direct**, contrairement aux trois voies précédentes qui ont
  toutes un prix catalogue lu en ligne sans contact commercial préalable.
- **contredit** : —

### E-FAB-018 — Drapage maison sous vide, cuisson étuve/four — voie complète, chiffrée à partir de `E-FAB-012`/`E-FAB-013`
- **quoi** : `modèle` (synthèse de voie de réalisation, construite sur des prix déjà lus dans ce
  catalogue — pas une nouvelle source externe unique)
- **origine** : assemblage de `E-FAB-012` (Suter Kunststoffe, matière) et `E-FAB-013` (Easy
  Composites, kit et méthode four domestique)
- **url** : voir `E-FAB-012`/`E-FAB-013`
- **archive** : voir `sources/FAB-012_...html`, `sources/FAB-013_...html`
- **chiffres/prix** : **matière** — tissu prepreg carbone au mètre carré, `E-FAB-013` :
  £42.77/m² (≈47 CHF/m², ordre de grandeur, change non figé) livré depuis le Royaume-Uni, ou
  plaque déjà pré-cuite `E-FAB-012` (Suter, Suisse, pas de drapage sur mesure possible avec une
  plaque déjà cuite — pour un vrai drapage il faut le tissu sec/prepreg non cuit, que Suter vend
  aussi séparément mais dont le prix n'a pas été relevé dans cette vague, `NOT DOCUMENTED`).
  **Outillage requis** : four domestique (température de palier ≥130 °C stable, cohérent avec
  cuisson standard époxy `E-FAB-001`/`E-FAB-002`), pompe à vide ou aspirateur d'atelier avec
  régulateur, sac à vide et consommables (bâche, mastic d'étanchéité, tissu d'arrachage, tissu de
  respiration) — kit complet Easy Composites £192.50 hors pompe, £435.00 avec pompe EC4 dédiée
  (192.50+242.50). **Compétence requise** : découpe de plis à l'orientation voulue, empilement
  soigné (alignement 0°/angulaire comme `E-FAB-008`), mise sous vide sans plis ni inclusion d'air,
  gestion de la rampe de température — compétence acquise en un ou deux essais ratés selon le
  témoignage indirect de `E-FAB-009` (Van Phillips lui-même a cassé ses premiers prototypes).
  **Risque principal** : porosité/inclusion d'air par mise sous vide imparfaite (dégrade
  directement la résistance en compression, donc la résistance en flexion — voir note de méthode
  en tête de §1), et non-respect du profil de température (sous-cuisson = résine molle,
  sur-cuisson = résine fragilisée). **Effort estimé** : `NOT DOCUMENTED` en jours par une source
  précise de ce catalogue — ordre de grandeur plausible à partir de `E-FAB-009` (plusieurs
  itérations physiques nécessaires) : 3 à 10 jours-personne pour une première lame fonctionnelle
  en comptant l'apprentissage, **estimation, pas une mesure**.
- **applicabilité DASH-01** : `directe` — c'est la voie qui correspond le mieux à « atelier
  universitaire » : équipement à moins de 500 CHF (`00_BRIEF_SOTA.md` §5), reproductible sans
  accès à un autoclave industriel
- **confiance** : moyenne — assemblage cohérent de deux sources à prix lus, mais aucune des deux
  sources ne documente un temps de fabrication réel en jours pour une pièce de la taille d'une
  lame de pied spécifiquement
- **détail** : Différence structurante avec `E-FAB-012` (plaque déjà cuite) : le drapage maison
  permet de reproduire le principe du brevet Van Phillips (`E-FAB-008`, orientation 0° au centre,
  angulaire aux bords, taper d'épaisseur par empilement progressif de plis) — une plaque plate
  pré-cuite ne le permet pas sans usinage/collage supplémentaire. C'est la seule voie de ce
  catalogue qui permette de contrôler l'orientation des fibres pli par pli.
- **contredit** : —

---

## 5. Précédents amateurs — cherchés activement, résultat majoritairement négatif

### E-FAB-019 — Instructables, recherche « prosthetic running blade » — ÉCHEC technique (page rendue en JavaScript)
- **quoi** : `publication` (résultat de recherche, pas un projet individuel)
- **origine** : Instructables.com, moteur de recherche interne
- **url** : https://www.instructables.com/search/?q=prosthetic%20running%20blade
- **archive** : `sources/FAB-017_instructables-search-prosthetic-blade_2026.html` — consulté le
  2026-09-21. **ÉCHEC confirmé** : page React rendue côté client, le HTML statique récupéré par
  `curl` ne contient que le squelette JavaScript de l'application, aucun résultat de recherche
  exploitable
- **chiffres** : `NOT DOCUMENTED`
- **prix** : sans objet
- **applicabilité DASH-01** : `nulle` (échec, aucune donnée)
- **confiance** : basse (rien lu)
- **détail** : Piège n°1 du brief confirmé une fois de plus sur ce site précis. Non recontourné
  par `web.archive.org` faute de temps dans cette vague — piste ouverte pour une vague ultérieure.
- **contredit** : —

### E-FAB-020 — Hackaday.io, liste curatée « Prosthetics Projects » — recherche active, résultat négatif net sur les membres inférieurs
- **quoi** : `publication` (liste curatée de projets, source secondaire agrégée mais directement
  consultable)
- **origine** : Hackaday.io, liste « Prosthetics Projects », curatée par Adam Fabio (rédacteur
  Hackaday)
- **url** : https://hackaday.io/list/5092-prosthetics-projects
- **archive** : `sources/FAB-018_hackadayio-prosthetics-list_2026.html` — consulté le 2026-09-21,
  contenu lu avec succès (contrairement à `E-FAB-019`)
- **chiffres** : **5 projets listés dans la liste curatée**, tous identifiés et lus :
  1. « Third World Medical Equipment (Arm) » — Daniel Mead, prothèse de **bras** low-cost,
     matériaux trouvables dans les pays en développement, Hackaday Prize 2017
  2. « Superhero Arm » — Coby Unger, prothèse de **bras** enfant ludique, Hackaday Prize 2015
  3. « OpenBionics Affordable Prosthetic Hands » — Open Bionics, **mains** prothétiques
     abordables à mécanisme différentiel verrouillable
  4. « RE-ARM » — yash.gajra56, prothèse de **main** contrôlée par commande vocale
  5. « Affordable Bionic Hands For Amputees » — Open Bionics, **mains** bioniques low-cost par
     scan/impression 3D
- **prix** : sans objet
- **applicabilité DASH-01** : `nulle` directement, mais **le résultat de la recherche lui-même
  est pertinent pour le mandat**
- **confiance** : haute pour le contenu de la liste elle-même (lu intégralement, pas un résumé)
- **détail** : **Résultat net et exploitable : zéro projet de membre inférieur, zéro lame de
  course, sur 5/5 projets listés dans la liste curatée de référence du site pour la catégorie
  « prosthetics ».** Tous les projets amateurs de prothèse trouvés dans cette liste de référence
  portent sur la **main ou le bras**, jamais sur le pied ou la jambe, et encore moins sur un
  élément à restitution d'énergie de type lame de course. Ceci confirme quantitativement, sur une
  source qui a l'ambition d'être exhaustive pour sa catégorie, ce que le mandat de cette vague
  soupçonnait : **la culture maker/hackerspace de la prothèse s'est concentrée presque
  exclusivement sur la main (impression 3D FDM simple, mécanisme visible, gratifiant à montrer)**,
  pas sur le pied ou la lame de course (charge cyclique élevée, matériau composite, plus difficile
  à réussir sans échec dangereux — cohérent avec le témoignage `E-FAB-009` sur les échecs de
  prototype de Van Phillips lui-même). Ce déséquilibre n'est documenté nulle part ailleurs dans ce
  catalogue et **change directement la lecture de la section précédents amateurs** : il n'y a
  probablement pas de précédent amateur de lame de course faute de tentatives publiées, pas
  seulement faute de succès publiés.
- **contredit** : —

### E-FAB-021 — GitHub, recherche « prosthetic running blade carbon fiber » — ÉCHEC technique (page rendue en JavaScript)
- **quoi** : `publication` (résultat de recherche)
- **origine** : GitHub.com, moteur de recherche de dépôts
- **url** : https://github.com/search?q=prosthetic+running+blade+carbon+fiber&type=repositories
- **archive** : `sources/FAB-019_github-search-prosthetic-running-blade_2026.html` — consulté le
  2026-09-21. **ÉCHEC confirmé** : page React, résultats de recherche chargés par appel API
  asynchrone non capturé par `curl`
- **chiffres** : `NOT DOCUMENTED`
- **prix** : sans objet
- **applicabilité DASH-01** : `nulle`
- **confiance** : basse
- **détail** : Piège n°1 du brief, troisième occurrence dans cette section. Non recontourné via
  l'API GitHub REST publique (`api.github.com/search/repositories?q=...`), qui aurait pu
  fonctionner sans rendu JavaScript — **piste concrète pour une vague ultérieure**, non tentée
  faute de temps ici.
- **contredit** : —

### E-FAB-022 — Open Source Leg (OSL), Neurobionics Lab, Université du Michigan — projet ouvert, composant pied non confirmé
- **quoi** : `prototype` (plateforme de recherche open-hardware, pas un produit commercial)
- **origine** : Neurobionics Lab (Elliott Rouse), University of Michigan, financement NSF, en
  collaboration avec Shirley Ryan AbilityLab et Dephy Inc.
- **url** : https://neurobionics.robotics.umich.edu/research/wearable-robotics/open-source-leg/ ;
  https://github.com/neurobionics/opensourceleg ; https://github.com/Tubbz-alt/opensourceleg-umich
- **archive** : `sources/FAB-016_neurobionics-opensourceleg_2026.html` — **ÉCHEC** (page laboratoire
  bloquée par un défi Cloudflare, contenu non récupéré) ; `sources/FAB-016b_github-opensourceleg-neurobionics_2026.html`
  — **dépôt logiciel (SDK) récupéré avec succès mais ne contient pas de description matérielle du
  pied/de la lame** (c'est le dépôt du SDK de contrôle, pas le dépôt CAO/mécanique) ; tentative
  `sources/FAB-016c_nsf-opensourceleg-paper_2020.pdf` **échouée** (connexion refusée sur
  `par.nsf.gov`) — trois tentatives, consultées le 2026-09-21
- **chiffres** : `NOT DOCUMENTED` **spécifiquement pour le composant pied/lame** malgré trois
  tentatives d'accès distinctes. Ce qui est confirmé par recoupement (recherche complémentaire,
  non relu sur une source primaire archivée dans cette vague — confiance dégradée en conséquence) :
  le projet utilise un connecteur d'emboîture (« shaft-socket connector ») en composite
  **carbone/Onyx imprimé en fibre continue**, et le projet est financé par la NSF, documenté sur
  GitHub avec du matériel téléchargeable (CAO et logiciel)
- **prix** : `NOT DOCUMENTED` — aucun total de nomenclature (BOM) confirmé par une source lue
  directement dans cette vague
- **applicabilité DASH-01** : `analogique` — projet explicitement cité par le mandat comme
  précédent à chercher, confirmé exister et être actif, mais **la question centrale pour ce
  catalogue (le pied/la lame est-il fabriqué sur mesure en composite, ou est-ce un pied
  prothétique du commerce acheté et boulonné à l'actionneur de cheville ouvert ?) reste sans
  réponse vérifiée** après trois tentatives d'accès
- **confiance** : basse — aucune donnée technique sur le composant pied n'a pu être lue
  directement dans une source primaire archivée cette vague
- **détail** : **C'est un résultat en soi, conforme à l'esprit du mandat** : l'Open Source Leg est
  le précédent le plus institutionnellement crédible cité par le mandat de cette vague pour la
  prothèse de jambe ouverte, mais son organe pied/lame — la pièce précise qui intéresse ce
  catalogue — n'a pas pu être documentée malgré trois voies d'accès tentées (page laboratoire,
  dépôt GitHub logiciel, article PDF NSF). L'hypothèse la plus probable, **non vérifiée** : l'OSL
  se concentre sur l'actionneur de cheville motorisé (le "leg" du nom), et utilise vraisemblablement
  un **pied prothétique passif du commerce** en aval (cohérent avec la pratique de recherche en
  prothèse robotisée, qui réutilise typiquement un pied ESR existant plutôt que d'en concevoir un
  nouveau) — mais ceci reste une hypothèse à vérifier, pas un fait établi par ce catalogue.
- **contredit** : —

### E-FAB-023 — e-NABLE — recherche active, confirmation que le réseau se concentre sur le membre supérieur
- **quoi** : `publication`/`prototype` (réseau de volontaires, pas un projet unique)
- **origine** : e-NABLE (« Enabling The Future »), réseau mondial de volontaires impression 3D
- **url** : http://enablingthefuture.org/
- **archive** : **non archivé par `curl` cette vague** — information obtenue via recherche web
  avant la limite de session, non re-vérifiée sur une page primaire archivée ; confiance dégradée
  en conséquence
- **chiffres** : `NOT DOCUMENTED`
- **prix** : sans objet
- **applicabilité DASH-01** : `nulle`
- **confiance** : basse — non re-vérifié sur archive primaire dans cette vague
- **détail** : e-NABLE est décrit de façon cohérente et répétée dans plusieurs sources
  indépendantes consultées (description du réseau) comme un réseau de volontaires produisant des
  **mains et bras** prothétiques low-cost imprimés en 3D pour enfants — **aucune mention de pied,
  de jambe, ou de lame de course** trouvée dans aucune des descriptions consultées. Ceci
  **confirme et renforce** le résultat de `E-FAB-020` (Hackaday.io) : les deux plus grands
  réseaux/agrégateurs de prothèses amateurs identifiés dans ce corpus sont concentrés sur le
  membre supérieur. **Cherché activement, rien trouvé sur le pied/la lame** — c'est la conclusion
  répétée de toute cette section 5, pas une lacune de recherche isolée.
- **contredit** : —

---

## 6. Ressources EPFL — ateliers et labos composites

### E-FAB-024 — MAKE@EPFL, espace LPAC (Laboratory for Processing of Advanced Composites) — accès supervisé, ré-vérifié
- **quoi** : `fournisseur` (ressource interne EPFL)
- **origine** : reprise et **ré-vérification** de `research/blade/sources/MAT-003_epfl-lpac-make.md`
  (campagne `research/blade/`, consultée 2026-09-14, confiance `moyenne` déclarée par cette
  campagne car re-vérification non garantie)
- **url** : https://make.epfl.ch/spaces/14
- **archive** : `sources/FAB-023_make-epfl-spaces-lpac_2026.html` — **ré-vérifié le 2026-09-21**,
  contenu identique à celui rapporté par `MAT-003` (même texte descriptif, même contact)
- **chiffres** : sans objet chiffré
- **prix** : `NOT DOCUMENTED` — coût horaire ou forfait matière **non publié sur cette page**, ni
  trouvé ailleurs cette vague
- **applicabilité DASH-01** : `directe` — c'est la ressource composite EPFL la plus documentée
  publiquement pour un usage MAKE (projet étudiant hors cours)
- **confiance** : **haute** pour le contenu de la page (ré-vérifié directement, deux lectures
  indépendantes à 7 jours d'écart donnent le même résultat), **moyenne** pour la procédure d'accès
  complète (formation, réservation, coût), qui n'est toujours pas publiée sur cette page
- **détail** : Confirmé mot pour mot par la ré-vérification : « The Laboratory for Processing
  Advanced composites is temporarily helping the MAKE initiative by supporting different projects
  in manufacturing part in composite materials. » Tag `#Composites`. **Accès : « Supervised
  Access », localisation MXH 020, coach nommé Gavin Waddell.** Contact général MAKE :
  make@epfl.ch, +41 21 693 94 31. Le lien externe « Useful links — Website to discover equipment »
  mentionné dans `MAT-003` est toujours présent sur la page mais **son URL cible n'a pas été
  résolue dans cette vague non plus** — liste d'équipement précise toujours `NOT DOCUMENTED`.
  **Changement constaté depuis `MAT-003`** : la page « Teaching » du LPAC
  (`https://www.epfl.ch/labs/lpac/page-139683-en.html/`, citée par `MAT-003` comme confirmant les
  TP composites MSE-340/MSE-440) **retourne maintenant une erreur 404** (page retirée ou
  déplacée entre le 2026-09-14 et le 2026-09-21) — voir `sources/FAB-024_epfl-lpac-teaching_2026.html`.
  Ce n'est pas nécessairement significatif (réorganisation de site courante), mais c'est un fait
  vérifié à signaler : **ne pas s'appuyer sur cette URL précise dans le rapport final**, chercher
  la page LPAC actuelle directement sur epfl.ch/labs/lpac si besoin.
- **contredit** : —

### E-FAB-025 — Ce qui reste `NOT DOCUMENTED` sur l'accès composite EPFL, et à qui le demander
- **quoi** : `modèle` (synthèse des trous identifiés, pas une nouvelle source)
- **origine** : synthèse de `E-FAB-024` et de la recherche de cette vague
- **url** : sans objet
- **archive** : sans objet
- **chiffres** : sans objet
- **prix** : `NOT DOCUMENTED`
- **applicabilité DASH-01** : `directe` — ce sont exactement les questions qu'un étudiant DASH-01
  devrait poser avant de compter sur cette voie
- **confiance** : sans objet (liste de questions, pas une affirmation factuelle)
- **détail** — **questions ouvertes à poser directement à `make@epfl.ch` ou à Gavin Waddell**,
  aucune ne doit être supposée ou inventée :
  1. L'accès au studio LPAC (MXH 020) est-il conditionné à un projet MAKE reconnu/une association
     étudiante, ou un projet de semestre individuel (type DASH-01) y a-t-il accès directement ?
  2. Y a-t-il un coût horaire, un forfait matière, ou un dépôt de garantie facturé à l'utilisateur ?
  3. Quel équipement précis est disponible (autoclave ? étuve ? presse chauffante ? découpe jet
     d'eau ou fraisage diamant en interne, ou uniquement drapage/cuisson ?) — la liste
     d'équipement externe liée par la page MAKE n'a pas été résolue dans cette vague ni la
     précédente
  4. Délai de formation/induction avant un premier accès autonome
  5. Existe-t-il, en dehors du LPAC/MAKE, un atelier de la Faculté ENAC (génie civil, matériaux de
     construction composites) ou du CCLAB (Composite Construction Laboratory, EPFL ENAC, existence
     du laboratoire confirmée par connaissance générale du nom mais **page publique non consultée
     cette vague, à vérifier** — `NOT DOCUMENTED`, étiqueté comme tel) qui accepterait un projet
     hors ENAC ?
  Aucune de ces cinq questions n'a de réponse inventée dans ce catalogue — c'est le résultat de
  cette section : **la voie EPFL existe et a un point d'entrée nommé (Gavin Waddell,
  make@epfl.ch), mais ses conditions d'accès réelles pour un projet DASH-01 ne sont pas
  publiques.**
- **contredit** : —

---

## 7. Tableau comparatif des voies de réalisation

### E-FAB-026 — Synthèse chiffrée des voies de réalisation (acheter est traité ailleurs, ici uniquement fabriquer/détourner/sous-traiter)
- **quoi** : `modèle` (synthèse propre à cette campagne, construite sur `E-FAB-012` à `E-FAB-018`
  et `E-FAB-022`/`E-FAB-017` ci-dessus — chaque ligne cite sa source)
- **origine** : synthèse interne
- **url** : sans objet
- **archive** : sans objet
- **chiffres** :

  | voie | matériau | fournisseur | prix unitaire (provenance) | délai | outillage requis | compétence requise | risque principal | effort estimé |
  |---|---|---|---|---|---|---|---|---|
  | découpe plat commerce | plaque carbone prepreg pré-cuite 2 mm | Suter Kunststoffe, CH (`E-FAB-012`) | CHF 85.75/340×300mm — **prix catalogue lu** | stock, expédition CH rapide, `NOT DOCUMENTED` en jours précis | scie/fraise diamant ou service découpe sur devis (`NOT DOCUMENTED`) | faible-moyenne (découpe uniquement, pas de drapage) | pas de taper ni d'orientation 0° optimisée (`E-FAB-008`) — lame sous-optimale en fatigue | 1–2 jours (découpe + finition bord) — **estimation** |
  | drapage maison sous vide | prepreg carbone au m² | Easy Composites, UK (`E-FAB-013`) | £42.77/m² tissu + £192.50 kit (£435 avec pompe) — **prix catalogue lu** | expédition UK→CH `NOT DOCUMENTED` en jours | four domestique ≥130 °C, pompe/aspirateur à vide, sac à vide | moyenne-haute (empilement, orientation, mise sous vide sans porosité) | porosité/mauvaise cuisson (résistance compression dégradée) | 3–10 jours (avec itérations d'apprentissage, `E-FAB-009`) — **estimation** |
  | impression 3D fibre continue | Kevlar/carbone-Onyx | Markforged (type) | `NOT DOCUMENTED` prix cette vague | rapide (heures d'impression) | imprimante fibre continue dédiée (coût capital élevé, non chiffré) | faible en usage, mais résultat mécaniquement inadapté | **rupture en fatigue en quelques centaines de cycles** (`E-FAB-015`, confiance basse car source non lue directement) | 1 jour, mais pièce non viable en l'état pour une lame de course |
  | détournement objet existant | carbone/verre 70/30 (branche d'arc) | Uukha via Bogensportwelt (`E-PRD-008`, vague A) | 475 EUR — **prix revendeur lu**, vague A | jusqu'à 12 semaines si commande spéciale | aucun (objet fini) — mais requalification structurelle nécessaire | faible pour l'achat, haute pour la requalification en fatigue (non faite dans ce corpus) | interface de fixation non prévue pour un pied de robot, à concevoir de zéro | `NOT DOCUMENTED` — dépend entièrement du travail de requalification |
  | sous-traitance façonnier | sur mesure, matière au choix | Composiflex, USA (`E-PRD-015`, vague A) | `NOT DOCUMENTED` — sur devis uniquement | `NOT DOCUMENTED` | aucun (le façonnier fabrique) | faible pour le donneur d'ordre, haute pour la spécification du cahier des charges | délai et coût réels inconnus tant qu'aucun devis n'est demandé | `NOT DOCUMENTED` |
  | atelier EPFL LPAC/MAKE | selon équipement disponible | MAKE@EPFL, LPAC (`E-FAB-024`) | `NOT DOCUMENTED` (coût horaire non publié) | `NOT DOCUMENTED` (formation préalable requise) | mis à disposition par le LPAC, liste précise `NOT DOCUMENTED` | à déterminer avec le coach Gavin Waddell | dépend de l'équipement réellement accessible, non confirmé | `NOT DOCUMENTED` |

- **prix** : voir tableau — chaque valeur porte sa propre étiquette de provenance, pas de valeur
  fusionnée
- **applicabilité DASH-01** : `directe` — c'est le livrable central de la section 4 du mandat
- **confiance** : moyenne — le tableau assemble des sources hétérogènes de confiance inégale
  (certaines lignes haute confiance avec prix lu, d'autres `NOT DOCUMENTED` sur plusieurs colonnes)
- **détail** : **Lecture du tableau** : sur les six voies couvertes, **seules deux ont un prix
  matière catalogue réellement lu et archivé** (découpe plat commerce, drapage maison) — ce sont
  aussi les deux seules pour lesquelles ce catalogue peut affirmer avec confiance qu'elles tiennent
  dans le budget de 500 CHF (`00_BRIEF_SOTA.md` §5). Les quatre autres voies (impression 3D,
  détournement, sous-traitance, atelier EPFL) ont chacune au moins un trou de donnée majeur
  (prix, délai, ou viabilité mécanique) qui empêche une comparaison chiffrée complète à ce stade —
  **un résultat en soi**, pas un défaut de cette synthèse : ce sont les quatre voies les moins
  mûres/les moins commerciales du corpus, cohérent avec leur nature (prototype de recherche,
  matériel détourné, devis sur mesure, ressource interne non tarifée publiquement).
- **contredit** : —
