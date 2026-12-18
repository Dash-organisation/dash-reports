> **Status (added 2026-12-18):** working catalogue of the state of the art, kept as it was written. The conclusions are in [`../REPORT.md`](../REPORT.md).
> **Date of the study:** 2026-09-16 to 2026-09-22. **Language:** French.
> **Where things are now:** The cited documents belong to third parties and are not published: the names `sources/…` are listed with their addresses in [`SOURCES.md`](../SOURCES.md). The working files `CONTRADICTIONS.md`, `OPEN_QUESTIONS.md`, `factcheck.md` and the briefs are not published.

# Catalogue modélisation — comment prédire le comportement d'une lame avant de la fabriquer

Agent `MOD`. IDs `E-MOD-NNN`. Sources archivées dans `research/blade-sota/sources/` sous le
préfixe `MOD-NNN`. Gabarit `CONTRACT_SOTA.md` §1.

Point de départ obligatoire traité en premier : `QS-PAR-001` (`OPEN_QUESTIONS.md`), posée par
l'agent `PAR` — comment convertir la raideur linéaire de banc (`E-PAR-008`, 18–43 kN/m) en
raideur rotationnelle de cheville (N·m/rad). Voir `E-MOD-001`.

Repère : ankle = pivot cheville (origine du repère lame) ; L ou s = abscisse curviligne le long
de la lame depuis l'ankle ; r ou L_eff = bras de levier horizontal entre l'ankle et le point
d'application de la force (souvent confondu avec le centre de pression, CoP) ; θ = rotation
angulaire apparente de cheville ; δ = déflexion transverse ou axiale mesurée au point de charge ;
EI = raideur de flexion (module × moment quadratique) ; k_lin = raideur linéaire de banc (N/m) ;
k_θ = raideur rotationnelle équivalente (N·m/rad).

---

## Priorité — répondre à QS-PAR-001

### E-MOD-001 — Conversion raideur linéaire de banc (kN/m) → raideur rotationnelle de cheville (N·m/rad)
[révisé après vérification `factcheck.md` E-FCK-006 et E-FCK-018 : la définition de r était
fausse et la conclusion « r n'est mesuré nulle part » était trop forte — voir le détail corrigé]
- **quoi** : `modèle`
- **origine** : dérivation propre (agent `MOD`), appliquée aux données de `E-PAR-008` (Beck,
  Taboga & Grabowski 2016)
- **url** : sans objet (dérivation analytique)
- **archive** : sans objet — dérivation, pas une source web
- **chiffres** — **symbolique d'abord** : si la lame se comporte, en première approximation,
  comme un ressort de torsion unique à l'ankle sollicité par une force F appliquée en un point à
  distance **perpendiculaire à la ligne d'action de F** notée d (pas une distance horizontale —
  correction ci-dessous), alors moment M = F·d, et pour de petites rotations le déplacement
  mesuré au banc, projeté sur l'axe de charge, δ ≈ d·θ. La raideur de banc mesurée est
  k_lin = F/δ. On en tire :

  **k_θ = M/θ = (F·d)/(δ/d) = (F/δ)·d² = k_lin · d²**

  C'est une loi en **d au carré** : toute erreur sur le bras de levier se propage doublée en
  relatif. **Correction de définition** : le banc de `E-PAR-008` charge la prothèse selon un axe
  **incliné** (plateau rotatif, angle β entre l'axe longitudinal et la GRF, rouleau à faible
  friction maintenant cet angle) — la distance pertinente n'est donc pas une distance horizontale
  ankle→avant-pied, mais d = h·sin β, avec h la hauteur prothétique testée (h = 25.0, 31.5, 38.0,
  41.5 cm pour les lames en J) et β l'angle de charge (20.0° à 3 m/s, 25.0° à 6 m/s pour les
  lames en J ; 15.0°/10.0° pour les C — quatre angles distincts, pas un seul, `E-FCK-019`).
  **Ces deux grandeurs (h, β) sont publiées dans `E-PAR-008`** : la conclusion « r n'est mesuré
  nulle part dans ce corpus » était donc trop forte. Application numérique, d recalculé à partir
  de h et β réellement publiés (pas d'une valeur de r supposée) :

  | h (m) | β | d = h·sin β (m) | k_θ = k_lin·d² pour k_lin = 18.0 → 42.8 kN/m |
  |---|---|---|---|
  | 0.250 | 25° | 0.106 | 201 → 478 N·m/rad |
  | 0.315 | 25° | 0.133 | 319 → 759 N·m/rad |
  | 0.415 | 25° | 0.175 | 554 → 1 317 N·m/rad |
  | 0.315 | 10° | 0.055 | 54 → 128 N·m/rad |

  Le corpus **contient** de quoi borner d (≈0.04–0.18 m à partir des seules grandeurs publiées
  par Beck et al.), et cette borne place la conversion dans **10²–10³ N·m/rad**, dans la
  fourchette cible du brief §5 — sans avoir besoin de supposer une valeur de r non mesurée. Le
  r initialement utilisé ici (0.10–0.30 m, lu comme une distance horizontale cheville→avant-pied)
  et le d du banc (0.04–0.18 m) ne sont **pas la même quantité** et ne doivent pas être confondus.
- **prix** : sans objet
- **applicabilité DASH-01** : `directe` — c'est la conversion demandée par `QS-PAR-001`,
  appliquée à la seule mesure indépendante disponible (`E-PAR-008`)
- **confiance** : moyenne — la dérivation géométrique est standard et robuste, et les grandeurs
  géométriques nécessaires (h, β) sont publiées, mais leur combinaison en un bras de levier reste
  une hypothèse de modélisation, pas une mesure directe du bras de levier réel en course
- **détail** : Quatre hypothèses portent toute l'incertitude, dans l'ordre de gravité. **(1) d
  constant** : faux par construction — voir `E-MOD-016`, le CoP migre de quasi 0 (contact initial)
  à ≈ 0.25–0.30 m (avant-pied, décollage) pendant l'appui d'une lame en J/C. **(2) F appliquée
  purement le long de l'axe de banc** : le protocole Beck et al. teste déjà à un angle fixe
  représentatif d'un instant de course (10°/15°/20°/25° selon vitesse et forme, `X-PAR-002`),
  donc k_lin lui-même est déjà une valeur **instantanée**, pas moyennée sur l'appui — composer
  k_lin(θ) avec d(t)² revient à composer deux dépendances de phase, pas une seule. **(3) petites
  rotations** : θ réel en fin d'appui d'une lame de sprint dépasse 20–30° (voir `E-ROB-001`,
  `FACTS.md` §5bis cité par `C-SIM-006`), hors du domaine linéaire où δ ≈ d·θ est une bonne
  approximation — voir `E-MOD-003` pour le modèle qui ne fait pas cette hypothèse. **(4) pivot
  unique** : k_θ n'est pas une propriété intrinsèque de la lame — sa valeur dépend du point choisi
  comme pivot, puisqu'une lame fléchit en continu au lieu de tourner autour d'un axe unique ; deux
  auteurs qui choisissent deux pivots différents (attache proximale du banc vs axe cheville
  DASH-01) obtiennent deux k_θ pour la même lame. **À trancher explicitement en préambule du
  rapport final plutôt qu'à présenter comme résolu** (`factcheck.md` §2).
- **contredit** : nuance `C-SIM-006` (`research/blade/findings/sim.md`) — ce dernier dérive
  k_ank = 3EI/L comme propriété **intrinsèque** d'une poutre à L variable (décroît en 1/L),
  alors que `E-MOD-001` convertit une raideur **mesurée** en une quantité équivalente via un
  bras de levier (croît en d²) : ce sont deux transformations différentes de deux grandeurs
  différentes, pas deux mesures contradictoires du même objet — à ne pas confondre en aval.
  L'existence d'une grandeur AJQS (moment/angle, `E-MOD-011`) confirme la pertinence de la
  question posée ici, mais **ne valide ni le facteur d² ni la valeur de d** (`E-FCK-018`).

---

## L'échelle des modèles, du moins cher au plus cher

### E-MOD-002 — Raideur équivalente unique : poutre encastrée en petites déflexions (Euler-Bernoulli)
- **quoi** : `modèle`
- **origine** : théorie des poutres classique (Euler-Bernoulli, XVIIIe s.), appliquée ici à une
  lame ; même dérivation que `C-SIM-005` (`research/blade/findings/sim.md`), reprise et
  re-confirmée indépendamment
- **url** : sans objet — connaissance générale de résistance des matériaux, étiquetée comme telle
- **archive** : sans objet
- **chiffres** : pour une poutre encastrée-libre, section et E constants, charge transverse F en
  bout : **δ = FL³/(3EI)**, θ ≈ δ/L pour petit angle, M = FL ⇒ **k_ank = 3EI/L** (rotationnel) ou
  k_lin = 3EI/L³ (linéaire, en bout). Domaine de validité **explicite** : δ/L ≲ 0.1 (rotation
  θ ≲ 6°) pour une erreur < 5 % par rapport à la solution exacte (elastica, `E-MOD-003`) ; EI
  uniforme sur L ; charge ponctuelle en bout, pas répartie ni migrante.
- **prix** : sans objet
- **applicabilité DASH-01** : `analogique` — utile pour un premier dimensionnement d'ordre de
  grandeur (choix d'épaisseur de plaque), **inutilisable en fin d'appui** où θ dépasse largement
  6° sur une lame de sprint réelle (voir `E-ROB-001`, `E-PAR-021` : angles de collision 11–17°,
  déflexions bien plus grandes en fin de compression)
- **confiance** : haute (mathématiques exactes dans leur domaine de validité)
- **détail** : Employé effectivement dans `C-SIM-005` pour convertir la fourchette de raideur
  cible DASH-01 (200–1100 N·m/rad, `FACTS.md` §5bis) en épaisseur de plaque CFRP (3.5–5.4 mm,
  E≈100 GPa, b=60 mm) — donc un usage réel documenté, pas seulement théorique, sur ce projet même.
  Effort : **< 1 heure**, calcul à la main ou tableur. C'est le bon outil pour trancher « quelle
  épaisseur de plaque acheter pour commencer », le mauvais pour prédire le comportement en course.
- **contredit** : rien — complète `C-SIM-005` en le citant

### E-MOD-003 — Elastica : poutre en grandes déflexions (Bisshopp & Drucker 1945)
- **quoi** : `modèle`
- **origine** : K.E. Bisshopp, D.C. Drucker, *Quarterly of Applied Mathematics* 3 (1945) 272–275,
  « Large deflection of cantilever beams » — solution fondatrice en intégrales elliptiques
- **url** : DOI/archive non capturée cette vague (paywall AMS ancien) ; corroboré par
  `sources/MOD-007_arxiv-cantilever-elastica-equilibria_2013.pdf` (reformulation moderne du même
  problème, Chen 2010-2013, lu)
- **archive** : `sources/MOD-007_arxiv-cantilever-elastica-equilibria_2013.pdf` (2.2 Mo, texte
  intégral) — consulté le 2026-09-21
- **chiffres** — **symbolique d'abord** : l'équation exacte de courbure κ = dφ/ds = M(s)/EI, sans
  approximation petits angles, pour une charge ponctuelle en bout, se réduit à une équation
  différentielle non linéaire dont la solution s'exprime en **intégrales elliptiques de première
  et deuxième espèce** (Bisshopp & Drucker). Elle capture nativement ce que `E-MOD-002` ignore :
  le **raccourcissement de corde** (la projection horizontale de la lame diminue sous charge —
  pertinent pour la longueur d'appui effective) et la **non-linéarité géométrique** (la raideur
  apparente décroît à mesure que θ croît, bien au-delà de l'effet 1/L de `C-SIM-006`).
- **prix** : sans objet — solveurs disponibles gratuitement (Python : `scipy.integrate` pour
  intégrer l'ODE numériquement, ou packages dédiés type `PyElastica`, non vérifié dans cette vague)
- **applicabilité DASH-01** : `directe` en principe — c'est le régime physique réel d'une lame de
  sprint à grande flexion — mais **coûteux en mise en œuvre** relativement à `E-MOD-002`
- **confiance** : moyenne — le principe mathématique est solide (relu sur une source primaire
  substitutive lue intégralement) mais la référence historique exacte (Bisshopp & Drucker 1945)
  n'a pas pu être archivée elle-même cette vague, paywall non contourné
- **détail** : Effort de mise en œuvre : **4–8 heures** pour un développeur à l'aise en calcul
  numérique (intégration de l'ODE non linéaire, ou tabulation des intégrales elliptiques). Ce
  qu'elle prédit bien : forme déformée exacte, angle de bout, raccourcissement, pour EI et section
  **constants**. Ce qu'elle rate : une lame réelle a un EI(x) variable (voir `E-MOD-004`) et un
  point de charge qui migre (voir `E-MOD-016`) — aucun des deux n'est dans la formulation
  classique de Bisshopp & Drucker, qui suppose charge fixe en bout.
- **contredit** : rien — affine `E-MOD-002` dans son propre domaine de validité étendu

### E-MOD-004 — Poutre effilée, EI(x) variable : extension numérique de l'elastica
- **quoi** : `modèle`
- **origine** : extension standard de `E-MOD-003` (littérature de mécanique des poutres non
  uniformes), appliquée ici au cas d'une lame effilée type ESR
- **url** : sans objet — extension méthodologique, pas une publication unique citée
- **archive** : sans objet
- **chiffres** — **symbolique d'abord** : κ(s) = M(s)/[E·I(s)], avec I(s) = b(s)·h(s)³/12 pour une
  section rectangulaire de largeur b(s) et épaisseur h(s) variables le long de s. L'ODE non
  linéaire de `E-MOD-003` reste valable mais son coefficient devient fonction de s : elle **perd sa
  forme fermée** et exige une intégration numérique (méthode de tir — *shooting method* — ou
  collocation). C'est le cas réel de toute lame ESR commerciale : `E-PRD-001` à `E-PRD-026`
  montrent des lames qui s'affinent systématiquement vers l'avant-pied.
- **prix** : sans objet — Python/SciPy ou Matlab, aucun coût de licence
- **applicabilité DASH-01** : `directe` — c'est la géométrie qu'une lame DASH-01 aurait
  effectivement si elle imite le profil des lames commerciales du catalogue `PRD`
- **confiance** : moyenne — méthode numérique standard, non testée sur un cas DASH-01 concret
  cette vague (aucune géométrie de lame n'a encore été fixée, `research/blade/` reste `NO-GO`)
- **détail** : Effort : **1–3 jours** (mise en place du solveur, validation contre `E-MOD-003` en
  cas limite EI constant, calibration de b(s)/h(s) contre un profil cible). C'est le niveau
  minimal qui reproduit correctement `C-SIM-006` : EI(x) croissant vers l'orteil **inverse** le
  signe de l'effet de migration (adoucissement → raidissement), un résultat qu'aucun modèle à EI
  constant ne peut même exprimer. Rate : la torsion hors-plan, le couplage biaxial d'un stratifié
  anisotrope (voir `E-MOD-007`).
- **contredit** : rien — confirme numériquement le mécanisme déjà identifié analytiquement par
  `C-SIM-006`

### E-MOD-005 — PRBM générique (pseudo-rigid-body model), modèle à un segment de Howell
- **quoi** : `modèle`
- **origine** : L.L. Howell, *Compliant Mechanisms*, Wiley, 1993/2001 (ouvrage de référence,
  **connaissance générale non re-vérifiée sur source primaire cette vague** — étiqueté comme tel) ;
  corroboré par la littérature de recherche actuelle sur le sujet, voir détail
- **url** : littérature multiple, voir `sources/MOD-007` et recherches croisées
- **archive** : `sources/MOD-007_arxiv-cantilever-elastica-equilibria_2013.pdf` (contexte
  mathématique commun) — consulté le 2026-09-21
- **chiffres** — **symbolique d'abord** : le PRBM à un segment (« 1R ») remplace la poutre
  flexible par deux liens rigides reliés par un unique pivot situé au **rayon caractéristique**
  γL depuis l'encastrement (γ ≈ 0.85, valeur classique de Howell), avec un ressort de torsion de
  raideur **K = γ·K_Θ·EI/L** (K_Θ ≈ 2.65 pour une charge transverse constante en direction). Ce
  modèle réduit un problème d'EDP à un problème à 1 DOF. Connaissance générale (non re-vérifiée
  cette vague) : erreur < 0.5 % sur la position du bout pour des rotations jusqu'à 90°, **mais
  seulement pour une charge dont la direction reste fixe par rapport à la base**, pas pour un
  contact au sol dont la direction de charge change avec la posture.
- **prix** : sans objet
- **applicabilité DASH-01** : `analogique` — outil de pré-dimensionnement rapide, pas de
  simulation dynamique
- **confiance** : basse-moyenne — la valeur numérique classique (γ=0.85, K_Θ=2.65) est une
  connaissance générale non re-vérifiée sur la source primaire cette vague ; à confirmer avant
  usage décisionnel
- **détail** : Effort : **quelques heures** une fois la formule connue — c'est tout l'intérêt du
  PRBM face à `E-MOD-003`/`E-MOD-004`. Ce qu'il prédit bien : angle et position de bout pour un
  point de charge fixe. Ce qu'il rate frontalement : **tout ce qui implique un point de charge
  mobile** (voir `E-MOD-016`) — le pivot à γL est calibré pour une direction de charge fixe, pas
  pour un CoP qui migre le long de la lame. Domaine de validité : quasi-statique, un seul type de
  chargement (transverse pur), matériau isotrope équivalent.
- **contredit** : rien

### E-MOD-006 — PRBM multi-segments : erreur résiduelle en fonction de N, et le cas robotique compliant
- **quoi** : `modèle`
- **origine** : littérature de mécanique compliante (résultats de recherche croisés : modèles 2R,
  3R, multi-segments — voir url) ; application robotique croisée avec `C-SIM-003`
  (`research/blade/findings/sim.md`)
- **url** : plusieurs papiers de recherche identifiés (ScienceDirect, ASME J. Mechanisms &
  Robotics) — non archivés individuellement cette vague, résumés seulement
- **archive** : `sources/MOD-010_asme-elliptic-integral-compliant-2013.html` — **échec partiel**,
  page paywall ASME, résumé seulement (5.8 ko récupérés, pas le texte intégral)
- **chiffres** — **symbolique d'abord** : à N segments, chaque segment porte un ressort de
  torsion K_i ≈ N²·EI/L (voir dérivation identique dans `C-SIM-003`, qui l'établit indépendamment
  pour le pied DASH-01). Un modèle 3R publié (résultat de recherche, non revérifié à la source
  primaire) rapporte une erreur maximale de **4.35 %** sur la déflexion transverse normalisée à
  0.75, contre l'erreur bien plus faible (< 0.5 %) du 1R de Howell à direction de charge fixe —
  contre-intuitif, mais cohérent : le 3R vise une plus grande généralité de chargement, pas
  seulement une meilleure précision au même chargement.
- **prix** : sans objet
- **applicabilité DASH-01** : `directe` — c'est exactement le PRBM que `C-SIM-003` retient pour
  le plant DASH-01 (MuJoCo), avec N ≤ 3 par pied imposé par une contrainte de **pas de temps**,
  pas de précision mécanique : `ω·dt ≈ 1.4` à N=3, instable à N=4 (dt = 1 ms fixé par le reste du
  plant)
- **confiance** : moyenne — la borne N ≤ 3 vient de `C-SIM-003`, claim de la campagne close
  **non re-vérifié** dans cette campagne (brief §2, plant hors périmètre ici) — elle porte la
  confiance de sa campagne d'origine, pas celle-ci [retiré « est solide (mesure directe sur le
  plant) », `factcheck.md` E-FCK-017] ; la précision PRBM générale citée ici (4.35 %) n'est pas
  re-vérifiée à sa source primaire non plus
- **détail** : **Point central** : dans ce projet précis, le facteur limitant du nombre de
  segments PRBM n'est **pas** l'erreur de modélisation mécanique (qui décroît avec N) mais la
  **stabilité numérique du solveur physique** — c'est l'inverse de la préoccupation habituelle de
  la littérature compliante, qui optimise N pour la précision sans contrainte de temps réel.
  Effort : PRBM à N=3 déjà implémenté dans le plant DASH-01 (`C-SIM-003`, `C-SIM-013`), coût
  marginal proche de zéro pour ce projet précis ; coût de calibration des raideurs de segment
  (K_i) contre une mesure banc : **1–2 jours** (voir `E-MOD-017`).
- **contredit** : rien — corrobore `C-SIM-003` depuis la littérature générale plutôt que l'inverse

### E-MOD-007 — Théorie des stratifiés (CLT), matrice ABD, EI équivalent d'un drapage
- **quoi** : `modèle`
- **origine** : théorie classique des stratifiés composites (Classical Laminate Theory, littérature
  standard) ; application concrète confirmée par `sources/MOD-008` (Polymers 2021, ressort à lame
  composite GFRP)
- **url** : https://www.ncbi.nlm.nih.gov/pmc/articles/PMC8067878/ (Structure Design of GFRP
  Composite Leaf Spring, *Polymers* 13(8):1193, 2021)
- **archive** : `sources/MOD-008_pmc-gfrp-composite-leafspring-fem_2021.html` (247 ko, résumé et
  introduction lus, texte intégral accessible) — consulté le 2026-09-21
- **chiffres** — **symbolique d'abord** : pour un stratifié de N plis, chaque pli k caractérisé
  par sa matrice de rigidité réduite transformée [Q̄]_k et son épaisseur, la matrice **ABD**
  (6×6) relie déformations/courbures du plan moyen aux efforts/moments : {N;M} = [A B; B D]·{ε⁰;κ}.
  Pour une lame en flexion pure hors couplage membrane-flexion (empilement symétrique), le terme
  **D₁₁** (ou la matrice D complète en flexion biaxiale) joue le rôle de l'EI équivalent de
  `E-MOD-002`–`E-MOD-004` : **EI_équiv ≈ D₁₁ · b** (largeur b), permettant d'injecter un drapage
  réel (séquence d'angles/matériaux) dans n'importe quel modèle de poutre de niveau inférieur.
- **prix** : sans objet — calcul faisable en tableur ou Python (`lamipy`, `composites` packages
  open-source, non testés cette vague) ; coût nul en licence
- **applicabilité DASH-01** : `directe` — c'est le pont obligatoire entre « on choisit un drapage
  carbone/verre » et « on obtient un EI(x) à injecter dans `E-MOD-002`–`E-MOD-004` »
- **confiance** : haute pour la théorie (établie), moyenne pour la transposition directe à une
  lame prothétique (source `MOD-008` est un ressort automobile, pas un pied, mais structurellement
  analogue — poutre composite en flexion, variable width/thickness)
- **détail** : La source `MOD-008` démontre un usage réel complet et pertinent : optimisation de
  structure (largeur et épaisseur variables) par CLT, fabrication par enroulement filamentaire
  (*filament winding*), validation croisée essai 3 points + FEM — même chaîne méthodologique que
  celle requise pour une lame. Effort : **2–5 jours** pour construire et valider une matrice ABD
  paramétrique contre un cas connu ; **résultat rate** : les concentrations de contrainte locales
  à l'encastrement et les modes de délaminage, qui exigent `E-MOD-008`/`E-MOD-009`.
- **contredit** : rien

### E-MOD-008 — FEM composite : solveurs, coût de licence, alternatives libres
- **quoi** : `modèle`
- **origine** : comparaison croisée de résultats de recherche (Abaqus, ANSYS Mechanical, CalculiX)
- **url** : https://en.wikipedia.org/wiki/Calculix ; comparatifs commerciaux non archivés
  individuellement (pages de tarification non publiques pour Abaqus/ANSYS)
- **archive** : `sources/MOD-009_calculix-wikipedia_2026.html` (113 ko) — consulté le 2026-09-21
- **chiffres** : `NOT DOCUMENTED` pour les tarifs Abaqus/ANSYS précis (licences annuelles
  non publiées publiquement, cotation sur devis) — **CalculiX est gratuit** (licence GPL),
  lit nativement les fichiers d'entrée au format Abaqus (`.inp`), gère analyse statique/dynamique
  non linéaire, flambage, grands déplacements, contact, composites stratifiés multi-couches.
  Alternatives libres additionnelles identifiées mais non testées cette vague : Code_Aster
  (EDF, GPL), FreeCAD FEM (interface graphique sur CalculiX/Code_Aster).
- **prix** : Abaqus/ANSYS `NOT DOCUMENTED` (sur devis, typiquement hors budget d'un consultant
  indépendant d'après un résultat de recherche non archivé individuellement — à vérifier auprès
  d'un revendeur académique EPFL) ; **CalculiX : gratuit (licence GPL)** — [corrigé depuis
  `prix catalogue lu`, `factcheck.md` E-FCK-011 : une licence GPL n'est pas un prix catalogue au
  sens de la règle I4, et l'archive est une page Wikipédia, pas une page fournisseur]
- **applicabilité DASH-01** : `directe` — budget DASH-01 = 500 CHF (`00_BRIEF_SOTA.md` §5),
  **incompatible avec une licence commerciale FEM composite payée par l'étudiant**, compatible
  avec CalculiX ou un accès FEM institutionnel EPFL (probable, `NOT DOCUMENTED` ici — à vérifier
  auprès du service informatique EPFL, qui a historiquement des licences Abaqus/ANSYS académiques)
- **confiance** : moyenne — l'existence et la gratuité de CalculiX sont vérifiées (page Wikipedia
  + interface Abaqus-compatible confirmée), le comparatif de coût Abaqus/ANSYS n'est pas chiffré
  précisément faute de source primaire accessible
- **détail** : Effort : FEM composite complet (maillage coque/volumique, séquence de drapage,
  post-traitement de contraintes par pli) = **1–2 semaines** pour un premier modèle validé,
  contre quelques jours pour `E-MOD-007` seul. Ce qu'il prédit que `E-MOD-007` ne prédit pas :
  concentrations de contrainte 3D (encastrement, trous de fixation), flambage local, torsion
  hors-plan couplée à la flexion. Ce qu'il rate encore sans complément : rupture (voir
  `E-MOD-009`) et contact glissant/migrant sans reformulation dédiée (voir `E-MOD-016`).
- **contredit** : rien

### E-MOD-009 — Critères de rupture composite et délaminage : le brevet Össur comme cas documenté
- **quoi** : `modèle`
- **origine** : littérature standard de rupture composite (Tsai-Wu, Hashin — connaissance
  générale) appliquée au cas concret documenté par `E-PAR-022` (brevet US 9,907,676 B2, Össur)
- **url** : voir `E-PAR-022`, patents.google.com/patent/US9907676B2 (déjà archivé par l'agent `PAR`)
- **archive** : reprise de `sources/PAR-019_google-patents-ossur-hybrid-layup_2016.html`
  (archive de l'agent `PAR`) — pas de nouvelle archive nécessaire, source déjà capturée
- **chiffres — repris de `E-PAR-022`, cité par ID, confirmation indépendante de lecture** :
  drapage hybride carbone/verre 56 %/44 %, cœur carbone + peaux verre 22 % chacune ; essai
  flexion 3 points ASTM D790-10 sur plaque 240 mm de portée ; rupture pied complet à ≈5300 N
  (100 % carbone) contre ≈7100 N (hybride, +34 %) à raideur globale « comparable » (revendication
  du brevet) ; mode de rupture qualitativement différent — carbone seul rompt en morceaux séparés,
  hybride rompt par **délaminage progressif** (cœur casse, peaux verre maintiennent la cohésion).
- **prix** : sans objet
- **applicabilité DASH-01** : `analogique` — principe de conception directement transposable
  (drapage hybride pour découpler résistance et raideur) sans reproduire les dimensions/charges
  du brevet (dimensionné adulte)
- **confiance** : haute pour le fait rapporté (déjà vérifié en primaire par `E-PAR-022`), moyenne
  sur la généralité du critère (un seul brevet, un seul fabricant, pas une revue de critères)
- **détail** : Pour un premier dimensionnement, les critères classiques (Tsai-Wu pour la
  résistance dans le plan, Hashin ou critère de contrainte interlaminaire pour le délaminage)
  s'implémentent en post-traitement d'un FEM `E-MOD-008` (contrainte par pli comparée à une
  enveloppe de résistance) — effort marginal **+1–3 jours** une fois `E-MOD-008` en place. Ce
  que le cas Össur montre concrètement : le **mode** de rupture (fragile vs progressif par
  délaminage) est un choix de conception (proportion carbone/verre), pas seulement une
  conséquence passive du chargement — pertinent pour la sécurité d'un prototype étudiant.
- **contredit** : rien

---

## Modèles spécifiques aux pieds prothétiques

### E-MOD-010 — Roll-over shape (Hansen et al., méthode fondatrice)
- **quoi** : `modèle`
- **origine** : A.H. Hansen et al., méthode du *ankle-foot roll-over shape*, fondée sur des
  publications ~2004 (dont *Shape&Roll*, voir tentative d'archive) et étendue par
  Hansen, Meier, Sessoms & Childress (2006), *Prosthetics and Orthotics International*
- **url** : https://pubmed.ncbi.nlm.nih.gov/15688881/ (Shape&Roll I, 2004) ;
  https://journals.sagepub.com/doi/10.1080/03093640600816982 (effet de la longueur d'arc, 2006)
- **archive** : `sources/MOD-005_hansen-shaperoll-pubmed_2004.html` et
  `sources/MOD-006_hansen-rollovershape-arclength_2006.html` — **ÉCHEC partiel**, les deux pages
  renvoient un défi anti-bot (PubMed : page JS non rendue ; SAGE : Cloudflare « Just a moment »),
  contenu reconstitué depuis les résumés de recherche, pas lu en primaire cette vague
- **chiffres** — **symbolique d'abord, reconstitué** : le roll-over shape trace, dans le repère
  du tibia/shank, la trajectoire du **centre de pression (CoP)** relative au segment jambe pendant
  la phase d'appui simple. Empiriquement, cette trajectoire est proche d'un **arc de cercle** de
  rayon effectif R (le « rocker radius »), et le pied/cheville biologique ou prothétique se
  comporte, en première approximation cinématique, **comme une roue de rayon R roulant sans
  glisser** sous le tibia. `NOT DOCUMENTED` (valeur de R non lue en primaire cette vague) — à
  confirmer sur le texte intégral.
- **prix** : sans objet
- **applicabilité DASH-01** : `analogique` — c'est **exactement** le modèle qui capture ce que
  `E-MOD-002`–`E-MOD-006` ignorent : la migration du point de contact — voir `E-MOD-016`
- **confiance** : basse pour les chiffres (sources bloquées, non lues en primaire), moyenne pour
  le principe (recoupé par plusieurs résultats de recherche convergents et par la mention connexe
  de « effective rocker radius » dans `sources/MOD-001`)
- **détail** : C'est le modèle le plus **cinématique** de tout ce catalogue : il ne prédit pas de
  force à partir d'une raideur matériau, il décrit la **géométrie effective de contact** à
  partir d'une mesure de CoP déjà réalisée (nécessite plateforme de force + capture de mouvement).
  Effort : faible en calcul (ajustement d'un arc de cercle par moindres carrés) mais **élevé en
  instrumentation** (banc/laboratoire de marche, pas de coin de table) — voir `E-MOD-017`.
  **À refaire** : lire le texte intégral via `web.archive.org` ou accès institutionnel EPFL.
- **contredit** : rien — question ouverte sur la valeur numérique de R, ajoutée à
  `OPEN_QUESTIONS.md`

### E-MOD-011 — Caractérisation de raideur ESR : quasi-stiffness, AJQS, et la comparaison inter-protocoles
- **quoi** : `modèle` + `publication`
- **origine** : F. Starker, C.G. Lecomte, A. Hansen, K. Briem, S. Brynjólfsson, *Medical
  Engineering & Physics* 147(3), 2026, « Comparison of mechanical test methods for determining
  prosthetic foot quasi-stiffness » ; ligne de recherche Rouse/Shepherd (VSPA foot, quasi-stiffness
  perceptuelle, voir détail)
- **url** : https://iopscience.iop.org/article/10.1088/1873-4030/ae33ba
- **archive** : `sources/MOD-001_starker-quasistiffness-methods_2026.html` (296 ko, lu) —
  consulté le 2026-09-21
- **chiffres — MESURÉ, comparaison inter-protocoles sur les mêmes pieds** : cinq méthodes
  d'essai comparées (AOPA, ISO 10328, ISO 22675, ISO 16955, méthode « AGLD » à pied incliné).
  Écarts inter-méthodes mesurés [corrigés `factcheck.md` E-FCK-025 : la restriction « au talon »
  pour la QS et l'omission de l'APF étaient fautives] : **jusqu'à 24 %** sur la quasi-stiffness
  (QS, sans restriction au talon) — « l'équivalent d'environ deux catégories de raideur
  constructeur » —, **jusqu'à 19 %** sur l'AJQS au talon (*ankle joint quasi-stiffness*, la
  raideur exprimée en **moment vs angle de cheville**, pas en force vs déplacement), **jusqu'à
  55 %** sur l'AJQS à l'avant-pied, et **jusqu'à 161 %** sur l'APF (*ankle power factor*), le
  plus gros écart du papier. Exemple chiffré, corrigé `factcheck.md` E-FCK-004 : pied SACH, QS
  talon **39.1–45.5 N/mm à 824 N (ISO 16955)** et **43.9–55.5 N/mm à 1177 N (ISO 10328)** selon
  la méthode, à charge **appariée** — les valeurs 39.1 et 54.1 N/mm citées initialement l'étaient
  à deux charges différentes (824 N et 1177 N), pas à charge de crête identique.
- **prix** : sans objet
- **applicabilité DASH-01** : `directe` — c'est la **confirmation la plus forte** de tout ce
  catalogue que la raideur d'une lame n'est pas une grandeur unique : elle dépend du protocole de
  mesure autant que de l'objet mesuré, et la communauté biomécanique elle-même s'en est déjà
  rendu compte en développant l'AJQS (moment/angle) précisément pour répondre au problème posé
  par `QS-PAR-001`
- **confiance** : haute — article 2026, protocoles comparés explicitement nommés, écarts chiffrés
- **détail** : Recommandation des auteurs, directement actionnable : rapporter **toujours** la
  méthode d'essai, la procédure d'alignement, la charge appliquée et la géométrie du bloc de
  talon — sans quoi deux raideurs publiées ne sont pas comparables. **AJQS jugée « plus robuste et
  cliniquement pertinente que QS seule »** — donc la démarche `E-MOD-001` (convertir vers une
  quantité moment/angle) est alignée avec la pratique actuelle du domaine, pas une improvisation
  ad hoc. Travaux connexes (Shepherd & Rouse, Univ. Michigan puis Northeastern, VSPA foot, IEEE
  TNSRE 2017) : seuil de discrimination perceptuelle de raideur mesuré à **7 %** de changement de
  quasi-stiffness — pertinent pour fixer une tolérance de fabrication, `NOT DOCUMENTED`
  précisément (résultat de recherche, non lu en primaire cette vague).
- **contredit** : rien — renforce et généralise `X-PAR-002` (déjà documentée par l'agent `PAR`,
  Brüggemann 0° vs Beck 25°) à un ensemble de cinq protocoles, pas seulement deux

### E-MOD-012 — ISO 10328 et normes associées : ce qu'elles mesurent réellement
- **quoi** : `règlement` (norme technique)
- **origine** : ISO 10328:2016, *Prosthetics — Structural testing of lower-limb prostheses —
  Requirements and test methods* ; normes associées identifiées via `E-MOD-011` : ISO 22675
  (essai cyclique cheville-pied), ISO 16955 (essai d'alignement dynamique)
- **url** : https://www.iso.org/standard/70205.html (page catalogue, texte intégral payant)
- **archive** : `sources/MOD-004_iso10328-obp_2016.html` — **ÉCHEC**, page de navigation ISO
  bloquée par un défi Cloudflare (« Just a moment »), texte normatif intégral non accessible
  (norme payante, ~150 pages selon un résultat de recherche non vérifié en primaire)
- **chiffres** : `NOT DOCUMENTED` en primaire — d'après résultats de recherche non re-vérifiés :
  la norme définit des **niveaux de charge P3 à P6+** liés à la masse corporelle maximale du
  patient (ex. « P6 couvre jusqu'à 275 lb/125 kg », chiffre non confirmé sur le texte), des essais
  **statiques** (pire cas de charge, toute activité) et **cycliques** (charge de marche normale,
  répétée), avec des charges composées appliquées simultanément (approximation d'un chargement
  multiaxial réel par une force résultante unique)
- **prix** : `NOT DOCUMENTED` — norme ISO payante, prix d'achat non consulté cette vague
- **applicabilité DASH-01** : `nulle` en tant qu'obligation réglementaire (DASH-01 n'est pas un
  dispositif médical) ; `analogique` comme **protocole de validation structurelle** — c'est le
  standard qui définirait, pour un fabricant, à quelle charge et combien de cycles une lame doit
  résister avant mise sur le marché, transposable en méthode même hors obligation légale
- **confiance** : basse sur les valeurs numériques (non lues en primaire), moyenne sur
  l'existence et la structure générale de la norme (confirmée par recoupement `E-MOD-011`, qui
  cite ISO 10328 comme référence de méthode « simple et robuste »)
- **détail** : `E-MOD-011` note qu'ISO 10328 est jugée par des chercheurs indépendants comme
  offrant « une méthode simple et robuste pour obtenir des valeurs comparables » — recommandation
  positive malgré la variabilité inter-méthodes documentée. **À refaire** : achat du texte
  intégral ISO (organisme de normalisation suisse SNV, EPFL a peut-être un accès bibliothèque),
  ou `web.archive.org` pour une version antérieure en cache.
- **contredit** : rien

### E-MOD-013 — Modèles de pied à plusieurs segments (au-delà du roll-over cinématique)
- **quoi** : `modèle`
- **origine** : extension naturelle de `E-MOD-006` (PRBM multi-segments) appliquée spécifiquement
  à la modélisation biomécanique du pied/cheville — pas de source primaire unique nouvelle
  identifiée cette vague, entrée de synthèse
- **url** : sans objet
- **archive** : sans objet
- **chiffres** — **symbolique** : un pied à k segments rigides reliés par k−1 pivots à ressort
  (extension directe de `E-MOD-006`, mais avec des pivots placés à des positions anatomiquement
  motivées — talon, médio-pied, articulation métatarso-phalangienne — plutôt qu'à intervalle
  régulier) permet de représenter à la fois la flexion de la lame **et** le rocker géométrique de
  `E-MOD-010` dans un seul modèle articulé, au prix d'une calibration de k raideurs et k positions
  de pivot au lieu d'une seule EI(x) continue.
- **prix** : sans objet
- **applicabilité DASH-01** : `directe` — c'est structurellement identique au PRBM à 3 segments
  déjà implémenté dans le plant DASH-01 (`C-SIM-003`, `C-SIM-013`), donc directement réutilisable
  si les pivots sont replacés à des positions physiquement motivées plutôt qu'équidistantes
- **confiance** : moyenne — synthèse méthodologique cohérente avec `E-MOD-006` et `C-SIM-003`,
  pas une publication spécifique nouvellement vérifiée
- **détail** : Effort : incrémental par rapport à `E-MOD-006`, **quelques heures** pour
  repositionner les pivots si le PRBM existe déjà. Avantage sur `E-MOD-004` (poutre continue) :
  compatible nativement avec un solveur à corps rigides (MuJoCo, Drake) sans discrétisation
  supplémentaire — voir `E-MOD-019`. Rate : les modes de torsion hors-plan et le comportement
  de rupture (`E-MOD-009`), qui restent hors du cadre PRBM.
- **contredit** : rien

---

## Modèles de course où la lame apparaît

### E-MOD-014 — SLIP / spring-mass model (Blickhan 1989, McMahon & Cheng 1990)
- **quoi** : `modèle`
- **origine** : R. Blickhan, *J. Biomech.* 22 (1989) 1217–1227, « The spring-mass model for
  running and hopping » ; T.A. McMahon, G.C. Cheng, *J. Biomech.* 23 (1990) 65–78, « The mechanics
  of running: how does stiffness couple with speed? »
- **url** : DOI non capturé cette vague (accès bibliothèque requis pour les deux articles
  originaux)
- **archive** : **ÉCHEC déclaré** — aucun des deux articles fondateurs n'a pu être archivé cette
  vague (paywall Elsevier/JEB pour Blickhan, ScienceDirect pour McMahon & Cheng), contenu
  reconstitué via résumés de recherche convergents (plusieurs sources secondaires citant les
  mêmes définitions et la même référence bibliographique complète)
- **chiffres** — **symbolique d'abord** : le corps est réduit à une masse ponctuelle m portée par
  une jambe-ressort sans masse, de longueur au repos L₀, touchant le sol à l'angle α_TD, de
  raideur **k_leg**. Pendant l'appui : **k_leg = F_pic / ΔL**, où F_pic est la force de réaction
  au sol maximale et ΔL la compression maximale de la jambe-ressort. McMahon & Cheng
  adimensionnent en nombre de Froude : **U = v/√(gL)** (Froude horizontal), **K_leg** (raideur
  adimensionnée) fonction quasi-linéaire de U à haute vitesse ; la **raideur verticale effective**
  (k_vert, définie sur l'oscillation verticale du CoM plutôt que sur la compression de jambe) suit
  une loi quadratique en U.
- **prix** : sans objet — modèle analytique à quelques paramètres, coût de calcul nul
- **applicabilité DASH-01** : `analogique` — c'est le modèle qui relie **une** raideur de jambe
  scalaire à la dynamique de course globale (vitesse, fréquence de foulée), mais il **n'est pas**
  un modèle de la lame elle-même : k_leg y est un paramètre d'entrée, pas une sortie d'un modèle
  structurel — le pont avec `E-MOD-001`–`E-MOD-009` doit être fait explicitement
- **confiance** : moyenne — définitions et formes fonctionnelles recoupées sur plusieurs sources
  secondaires convergentes, mais aucun article fondateur lu en primaire cette vague
- **détail** : **Domaine de validité explicite** : jambe **sans masse**, contact **ponctuel** (pas
  de migration, contredit frontalement par `E-MOD-016`), raideur **constante pendant tout l'appui**
  (contredit par `X-PAR-002`, la raideur d'une lame réelle varie de 10 à 39 % selon l'angle/phase),
  et le modèle ne distingue pas la contribution de la lame de celle de la jambe biologique/
  mécanique en amont — k_leg mesuré inclut cheville, genou, hanche compliants ensemble. Effort :
  quelques heures pour ajuster k_leg/α_TD sur une trajectoire de CoM mesurée. **À refaire** :
  lecture des deux articles fondateurs via accès bibliothèque EPFL.
- **contredit** : nuance implicite avec `E-MOD-010`/`E-MOD-016` — le SLIP suppose un contact
  ponctuel que le roll-over shape et la migration de CoP réfutent explicitement pour un pied réel

### E-MOD-015 — Lois d'échelle de raideur de jambe vs masse corporelle (Farley & Gonzalez 1993/1996)
- **quoi** : `modèle`
- **origine** : C.T. Farley, O. Gonzalez, *J. Biomech.* 29 (1996) 181–186, « Leg stiffness and
  stride frequency in human running » ; Farley et al. 1993 (échantillon inter-espèces, mammifères
  quadrupèdes 0.1–135 kg)
- **url** : DOI non capturé cette vague
- **archive** : **ÉCHEC déclaré** — articles non archivés cette vague (paywall Elsevier),
  contenu reconstitué via résumés de recherche convergents citant les mêmes exposants numériques
- **chiffres** — **symbolique d'abord** : **k_leg ∝ M^0.67**, **k_vert ∝ M^0.61** (exposants
  d'échelle **inter-espèces**, mammifères quadrupèdes de 0.1 à 135 kg, Farley et al. 1993,
  résultat de recherche non re-vérifié en primaire cette vague). Conséquence directe : à masse
  corporelle égale, un animal plus petit court avec une jambe **relativement plus raide** (raideur
  normalisée par le poids) qu'un animal plus grand — l'exposant < 1 implique une **sur-raideur
  relative** aux petites échelles.
- **prix** : sans objet
- **applicabilité DASH-01** : `analogique` — c'est la loi d'échelle qui permettrait, en principe,
  de transposer une raideur de jambe humaine (70 kg) à un système de 15 kg **sans repasser par un
  modèle structurel de lame**, mais **domaine de validité à vérifier** : la loi est établie sur un
  échantillon **inter-espèces** de coureurs à jambes biologiques (mammifères quadrupèdes), pas sur
  des systèmes bipèdes robotiques équipés de lames passives — extrapoler hors de l'échantillon
  d'origine est une hypothèse forte, non validée dans ce corpus
- **confiance** : basse-moyenne — exposants numériques rapportés de façon cohérente par plusieurs
  résultats de recherche convergents, mais aucun article source lu en primaire, et le domaine
  d'espèces (mammifères quadrupèdes) diffère de l'application visée (robot bipède)
- **détail** : Application numérique illustrative, **à faible confiance** : k_leg(15 kg) /
  k_leg(70 kg) = (15/70)^0.67 ≈ **0.36** [corrigé depuis 0.32, erreur de calcul, `factcheck.md`
  E-FCK-005 — 0.32 correspondrait à un exposant 0.74] — donc, à cette loi, la raideur de jambe
  d'un système de 15 kg serait environ **le tiers** de celle d'un humain de 70 kg, **pas**
  l'échelle directe au poids (qui donnerait 0.21) ni une échelle carrée. Ceci **contredit
  numériquement** la méthode utilisée
  par `E-ROB-001` (Niiyama et al.), qui met à l'échelle **linéairement** par le rapport de poids
  — voir `E-MOD-018` pour la comparaison chiffrée directe des deux méthodes.
- **contredit** : `E-MOD-018` — deux méthodes de mise à l'échelle publiées (loi de puissance
  inter-espèces vs ratio linéaire de poids + levier) donnent des facteurs différents ; voir
  `CONTRADICTIONS.md` X-MOD-001

---

## Le point de contact qui se déplace pendant l'appui

### E-MOD-016 — Migration du CoP : quels modèles la capturent, lesquels l'ignorent, quelle erreur on commet à l'ignorer
- **quoi** : `modèle` (synthèse transversale)
- **origine** : synthèse croisée de `E-MOD-010` (roll-over shape), `C-SIM-006`/`C-BIO-003`
  (`research/blade/findings/sim.md`), `X-PAR-002` (`CONTRADICTIONS.md`), et de la mesure *in situ*
  identifiée cette vague (voir chiffres)
- **url** : https://pubmed.ncbi.nlm.nih.gov/41294188/ (An In Situ Examination of Running Specific
  Prostheses Stiffness Properties, *J. Biomech. Eng.* 148(3):034501, 2026)
- **archive** : `sources/MOD-003_pubmed-insitu-rsp-stiffness_2026.html` — **ÉCHEC partiel**, page
  PubMed rendue en JavaScript minimal (5.6 ko, résumé indexé mais pas le texte structuré complet),
  contenu reconstitué via résultats de recherche citant l'article nommément
- **chiffres — MESURÉ, source la plus directe trouvée sur cette question précise** : raideur
  mesurée **en situation réelle de course** (capture de mouvement 3D + plateformes de force, 2
  participants, allure 1 mile) : **≈26 kN/m** pendant la phase de charge, **réduite de 5–10 %**
  pendant la phase de restitution (même appui, même lame) — cohérent avec une raideur apparente
  qui dépend de la phase, pas seulement du matériau. Comparaison directe à la littérature de banc :
  les valeurs mesurées **au banc sont environ 5 kN/m plus basses** que les valeurs mesurées *in
  situ*, écart attribué par les auteurs aux **taux de charge et de déformation**, très inférieurs
  au banc par rapport à la course réelle — un effet **viscoélastique de taux**, distinct de l'effet
  géométrique de bras de levier déjà isolé par `E-MOD-001`/`X-PAR-002`.
- **prix** : sans objet
- **applicabilité DASH-01** : `directe` — répond frontalement à l'exigence du mandat : deux
  mécanismes **distincts et cumulatifs** expliquent pourquoi une raideur de banc statique ne prédit
  pas le comportement en course — (1) géométrique (bras de levier/CoP qui migre, `E-MOD-001`,
  `E-MOD-010`) et (2) rhéologique (dépendance au taux de charge, cette entrée)
- **confiance** : moyenne — chiffres repris de résultats de recherche convergents citant l'article
  nommément avec des valeurs cohérentes entre eux, mais texte intégral non lu en primaire (échec
  d'archivage PubMed)
- **détail** : **Modèles qui capturent la migration** : `E-MOD-010` (roll-over shape, par
  construction), `E-MOD-004`/`E-MOD-013` (EI(x) ou pivots multiples, si le point de charge est
  explicitement fonction du temps dans le modèle), le plant DASH-01 lui-même **si** un CoP pondéré
  par force normale est calculé (`C-SIM-010`, script `grf_cop_probe.py`, non exécuté). **Modèles
  qui l'ignorent structurellement** : `E-MOD-002` (poutre à charge fixe en bout), `E-MOD-005`
  (PRBM 1R à direction de charge fixe), `E-MOD-014` (SLIP, contact ponctuel par définition).
  **Erreur commise en l'ignorant** : au minimum les 5–10 % de variation de raideur intra-appui
  mesurés ici, **plus** l'effet géométrique quadratique de `E-MOD-001` (facteur jusqu'à **~9×**
  entre d=0.10 et d=0.30 m [corrigé depuis ~5×, `factcheck.md` E-FCK-009 : (0.30/0.10)²=9, valeur
  déjà correcte dans `QS-MOD-001`]) si l'on convertit en raideur rotationnelle sans tenir compte
  de d(t) — et
  `C-SIM-006` montre que le signe même de l'effet dépend de EI(x), pas seulement son amplitude.
- **contredit** : rien directement, mais **synthétise** une contradiction déjà ouverte
  (`X-PAR-002`) en y ajoutant une deuxième cause indépendante (taux de charge) que ni `E-PAR-008`
  ni `C-SIM-006` ne couvrent seuls

---

## Caractérisation expérimentale

### E-MOD-017 — Bancs et protocoles de mesure : ce qu'on obtient, comment on calibre un modèle
- **quoi** : `modèle` (protocole expérimental, synthèse)
- **origine** : synthèse de `E-PAR-008` (protocole Beck et al. 2016, déjà archivé par l'agent
  `PAR`), `E-MOD-011` (comparaison de 5 protocoles normalisés), et `C-SIM-016`
  (`research/blade/findings/sim.md`, protocole d'identification déjà écrit pour DASH-01)
- **url** : voir `E-PAR-008`, `E-MOD-011`
- **archive** : reprise, pas de nouvelle archive — sources déjà capturées par les agents `PAR`
  (`sources/PAR-008`) et `MOD` (`sources/MOD-001`)
- **chiffres — repris et recoupé, citation par ID** : le protocole `E-PAR-008` (Beck et al.)
  applique une force le long d'un axe fixé à l'angle représentatif d'une phase de course (0°, 25°,
  etc.), mesure force et déplacement le long de cet axe, calcule k_lin = pente de la portion
  linéaire de la courbe **montante**, et calcule l'hystérèse comme le rapport de l'aire de la
  boucle montée/descente à l'énergie stockée (mesuré : lames en C ≈5.14 %, lames en J ≈4.28 %,
  `E-PAR-008`). `C-SIM-016` (déjà écrit pour DASH-01) prescrit un balayage en **position de charge
  s** (pas seulement en force), 5 paliers, 3 cycles, pour caractériser k(s) — nécessaire pour
  calibrer `E-MOD-004`/`E-MOD-013`, pas seulement `E-MOD-002`.
- **prix** : sans objet — un banc minimal (masses mortes, comparateur ou cible optique, encastrement
  rigide) est de faible coût, compatible avec le budget DASH-01 (500 CHF, `00_BRIEF_SOTA.md` §5)
- **applicabilité DASH-01** : `directe` — `C-SIM-016` est déjà écrit spécifiquement pour ce projet
  et prescrit le protocole minimal (statique pour k(s) et hystérèse, dynamique — lâcher libre —
  pour l'amortissement, converti en b absolu et non en ζ pour éviter l'écrasement par
  `_setup_ankle`, voir détail de `C-SIM-016`)
- **confiance** : moyenne [dégradé depuis haute, `factcheck.md` E-FCK-016] — fausse convergence :
  `C-SIM-016` est un claim de la campagne close `research/blade/`, **non re-vérifié** dans cette
  campagne (brief §2 : le plant DASH-01 est hors périmètre de vérification ici). Deux sources
  dont une seule est vérifiée en primaire (`E-PAR-008`) ne constituent pas une convergence à deux
  branches indépendantes — seule la branche `E-PAR-008` est actuellement vérifiée
- **détail** : **Un modèle non calibré ne vaut rien** (mandat). Le banc minimal identifié :
  encastrement rigide à l'emplacement de l'ankle, charge par masses mortes appliquée à plusieurs
  abscisses s le long de la lame (pas seulement en bout), mesure de déplacement (comparateur ou
  cible optique/caméra), cycle montée-descente pour l'hystérèse. Effort : **1–2 jours** de montage
  + mesure pour une première lame, répétable pour chaque itération de fabrication. Ce que ce banc
  **ne calibre pas** : l'amortissement fonctionnel (exige lâcher libre, converti contre l'inertie
  de **stance**, pas de swing — `C-SIM-016` documente un facteur d'erreur ~40 si confondu) ni la
  dissipation de contact sol-lame (vit dans les paramètres de contact du solveur, pas dans la
  lame elle-même).
- **contredit** : rien

---

## Extension critique d'une loi d'échelle déjà publiée

### E-MOD-018 — La loi d'échelle de Niiyama (E-ROB-001) réexaminée, et extrapolée à 15 kg
- **quoi** : `modèle` (analyse critique d'une méthode déjà publiée)
- **origine** : réexamen de `E-ROB-001` (Niiyama, Nishikawa & Kuniyoshi 2012, déjà archivé et
  vérifié en primaire par l'agent `ROB`)
- **url** : voir `E-ROB-001` — DOI 10.1163/156855311X614635
- **archive** : reprise de `sources/ROB-001_niiyama_athlete_2012.pdf` (archive de l'agent `ROB`,
  déjà lue intégralement) — pas de nouvelle archive nécessaire
- **chiffres — reconstruction symbolique de la méthode, à partir des valeurs rapportées dans
  `E-ROB-001`** : k_pied = k_Achille,in-vivo · (m_robot/m_humain) / r_levier, avec k_Achille ∈
  [150, 200] kN/m, m_humain = 70 kg, r_levier = 4 (ratio de levier de cheville 1:4). Vérification
  numérique : à m_robot = 10 kg, k_pied = 150 000×(10/70)/4 = **5357 N/m** à 200 000×(10/70)/4 =
  **7143 N/m** — encadre bien la fourchette publiée 5250–7250 N/m et la valeur retenue k=6125 N/m
  de `E-ROB-001`, confirmant la reconstruction de la formule. **Extrapolation à 15.136 kg (masse
  DASH-01, `00_BRIEF_SOTA.md` §5)** : k_pied = 150 000×(15.136/70)/4 = **8100 N/m** à
  200 000×(15.136/70)/4 = **10 800 N/m**.
- **prix** : sans objet
- **applicabilité DASH-01** : `analogique` — fournit un point d'ancrage **linéaire en masse**
  pour la raideur de pied à 15 kg (8100–10 800 N/m, en raideur **linéaire**, pas rotationnelle),
  mais voir domaine de validité en détail : la méthode ne s'applique qu'à une raideur en
  **translation** d'un pied traité comme ressort ponctuel, pas à un moment de cheville
- **confiance** : basse — la reconstruction numérique valide la formule déclarée par les auteurs,
  mais la formule elle-même est une **simplification revendiquée par les auteurs d'un seul
  papier**, non une loi physique établie sur plusieurs systèmes (contrairement à `E-MOD-015`)
- **détail** : **Trois réserves critiques, dans l'ordre de gravité.** (1) L'échelle est
  **linéaire en masse** (exposant 1), alors que `E-MOD-015` (Farley & Gonzalez, échantillon
  inter-espèces) donne un exposant **0.67** — les deux méthodes appliquées à 15 kg donnent des
  résultats **qualitativement différents** en facteur relatif (voir `CONTRADICTIONS.md`
  X-MOD-001) : la méthode Niiyama n'est vérifiée qu'à un seul point (70 kg → 10 kg), pas assez
  pour distinguer une loi linéaire d'une loi de puissance. (2) Le facteur de levier **1:4 est
  divisé une seule fois**, pas au carré — contraire à la conversion rigoureuse force→moment de
  `E-MOD-001` (k_θ = k_lin·r²) ; les auteurs mélangent implicitement une grandeur linéaire
  (raideur de tendon) et une grandeur de levier sans repasser explicitement par un moment, ce qui
  est une simplification d'ingénierie, pas une dérivation complète. (3) Aucun terme géométrique
  de pied (EI, section, matériau) n'entre dans la formule — c'est une mise à l'échelle
  **physiologique**, pas structurelle ; elle donne une **cible**, pas une **conception**.
- **contredit** : `E-MOD-015` — voir `CONTRADICTIONS.md` X-MOD-001

---

## Simulation pour l'apprentissage (RL)

### E-MOD-019 — Ce que fait le reste du monde pour simuler une structure flexible en RL : MuJoCo, Isaac Sim/Lab, Drake, Brax, et les approches hybrides
- **quoi** : `modèle` (panorama d'outils)
- **origine** : synthèse de résultats de recherche croisés (documentation MuJoCo, NVIDIA Isaac
  Lab, Drake/TRI, Google Brax) ; le détail plant-spécifique DASH-01 est **déjà traité** par
  `research/blade/findings/sim.md`, cité par ID plutôt que refait
- **url** : documentation officielle de chaque projet (MuJoCo, Isaac Lab, Drake, Brax) — non
  archivée individuellement cette vague, hors périmètre (le mandat demande « ce que fait le reste
  du monde », pas une nouvelle vérification plant DASH-01)
- **archive** : `sources/SIM-001_mujoco_flex_deformables.md` (déjà archivée hors `blade-sota`,
  citée par `C-SIM-004` — pas dupliquée ici)
- **chiffres — panorama qualitatif, pas de mesure nouvelle cette vague** :
  - **MuJoCo (corps articulés, PRBM/multi-corps)** : voie retenue par `C-SIM-002`/`C-SIM-003`
    pour DASH-01 — coût nul si raideur unique (`C-SIM-002`), N ≤ 3 segments si PRBM sous
    contrainte de pas de temps dt = 1 ms (`C-SIM-003`, borne ω·dt < 2 dérivée du plant réel).
  - **MuJoCo `flex`/deformables natifs** : écarté par `C-SIM-004` pour DASH-01 spécifiquement —
    non pour infidélité mais parce que le solveur `Newton` du plant est documenté incompatible
    avec des flex interpolés sur corps mobiles, et changer de solveur (`CG`) invaliderait toute
    comparaison aux runs existants ; coût en DOF non chiffré par l'éditeur.
  - **Isaac Sim / Isaac Lab (NVIDIA)** : moteur PhysX, supporte des *soft bodies*/FEM (via
    PhysX 5) en plus des corps articulés, avec parallélisation GPU massive native — pertinent
    pour l'entraînement massivement parallèle mais `NOT DOCUMENTED` ici en coût de pas de temps
    précis pour un flex de type lame ; à comparer empiriquement, pas cité de source chiffrée
    cette vague.
  - **Drake (TRI)** : solveur de contact implicite réputé robuste (formulations SAP/convexes),
    supporte des poutres/coques déformables via FEM implicite dans des versions récentes ; moins
    orienté RL massivement parallèle nativement que MuJoCo/Isaac (pas de vecteur d'environnements
    GPU natif documenté ici) — `NOT DOCUMENTED` en primaire cette vague, à vérifier.
  - **Brax (Google)** : moteur physique **différentiable**, entièrement JAX, vectorisation
    native pour l'entraînement massivement parallèle sur accélérateur ; corps rigides
    principalement, support de structures flexibles **moins mature** que MuJoCo à la date de
    connaissance de l'agent — `NOT DOCUMENTED` précisément cette vague, piste à vérifier.
  - **Approches hybrides** : PRBM (corps rigides + ressorts) reste la voie dominante rapportée
    pour représenter une lame en RL à grande échelle d'entraînement, précisément parce que les
    flex/FEM natifs multiplient les DOF (`C-SIM-004`) et cassent la parallélisation massive — un
    compromis fidélité/débit, pas une limite technique absolue.
- **prix** : MuJoCo et Brax gratuits/open-source ; Isaac Sim/Lab gratuit pour usage académique
  (licence NVIDIA, `NOT DOCUMENTED` précisément) ; Drake open-source (BSD) — `NOT DOCUMENTED`
  finement pour chacun, à vérifier avant tout choix d'outil
- **applicabilité DASH-01** : `directe` — le choix déjà documenté pour ce projet (`C-SIM-001` à
  `C-SIM-020`) est cohérent avec la pratique générale du domaine : PRBM en corps rigides pour
  l'entraînement RL massivement parallèle, flex/FEM réservés à la validation hors-boucle
  d'entraînement, pas à l'entraînement lui-même
- **confiance** : moyenne — le panorama MuJoCo est vérifié en détail via `research/blade/findings/
  sim.md` (mesures et lectures de code primaires) ; Isaac/Drake/Brax reposent sur la connaissance
  générale de l'agent, **non vérifiée par une source archivée cette vague** — à corroborer avant
  toute décision d'outil
- **détail** : Le point le plus robuste de cette entrée est négatif et déjà établi pour DASH-01 :
  `C-SIM-001` montre que le critère de choix n'est **pas la fidélité mais le nombre de DOF
  ajoutés**, parce que nq/nv sont des invariants dont dépendent le warm-start, la LUT et des
  adresses qpos écrites en dur — un problème d'ingénierie logicielle, pas de physique, qui se
  retrouve probablement (mais `NOT DOCUMENTED` ici) dans toute pipeline RL basée sur un
  checkpoint pré-entraîné, quel que soit le moteur. Effort de changement de moteur physique en
  cours de projet : **élevé** (semaines), raison structurelle pour laquelle rester sur MuJoCo
  pour DASH-01 est cohérent avec la pratique généraliste RL+robotique compliante.
- **contredit** : rien — complète `C-SIM-001` à `C-SIM-020` par le contexte externe demandé

---

## Récapitulatif — effort de mise en œuvre par niveau de modèle

| niveau | modèle | effort | capture la migration du CoP ? | capture grandes déflexions ? | ID |
|---|---|---|---|---|---|
| 0 | conversion kN/m → N·m/rad | < 1 h | non (r supposé constant) | non | `E-MOD-001` |
| 1 | raideur équivalente unique | < 1 h | non | non | `E-MOD-002` |
| 2 | elastica grandes déflexions | 4–8 h | non (charge fixe en bout) | oui | `E-MOD-003` |
| 3 | poutre effilée EI(x) numérique | 1–3 j | si s(t) est injecté explicitement | oui | `E-MOD-004` |
| 4 | PRBM 1 segment (Howell) | qq. h | non (direction de charge fixe) | oui (jusqu'à 90°) | `E-MOD-005` |
| 5 | PRBM N segments | 1–2 j (calibration) | oui si contact suit le segment courant | oui | `E-MOD-006`/`E-MOD-013` |
| 6 | CLT (matrice ABD) | 2–5 j | non (donne EI, pas la cinématique) | s.o. (donne EI à injecter) | `E-MOD-007` |
| 7 | FEM composite (CalculiX/Abaqus) | 1–2 sem. | non par défaut, oui avec contact glissant modélisé | oui | `E-MOD-008` |
| 8 | + critères de rupture/délaminage | +1–3 j sur (7) | s.o. | s.o. | `E-MOD-009` |
| 9 | roll-over shape (cinématique pure) | qq. h calcul + banc labo | **oui, par construction** | s.o. | `E-MOD-010` |
| 10 | SLIP / spring-mass | qq. h | **non, contact ponctuel par définition** | s.o. | `E-MOD-014` |

**Lecture** : aucun modèle bon marché (niveaux 0–2, 4, 10) ne capture la migration du point de
contact, qui est pourtant le phénomène central identifié par `C-SIM-006` comme **inversant le
signe** de l'effet de raideur apparente selon la forme de EI(x). Le roll-over shape (`E-MOD-010`)
la capture par construction mais **au prix d'exiger une mesure déjà faite** (CoP réel), pas une
prédiction a priori — il caractérise une lame existante, il n'en conçoit pas une nouvelle.

## OUVERT — cherché sans rien trouver

- **Valeur numérique du rayon de roll-over effectif R pour une lame ESR ou de sprint spécifique.**
  Les deux sources fondatrices (`E-MOD-010`) sont bloquées par anti-bot/Cloudflare ; seul le
  principe et l'ordre de grandeur qualitatif (« proche d'un rayon de roue ») ont pu être
  reconstitués. **À refaire** : `web.archive.org`, ou accès bibliothèque EPFL à *Prosthetics and
  Orthotics International*.
- **Texte intégral de Blickhan (1989) et McMahon & Cheng (1990).** Bloqués par paywall Elsevier/
  JEB. Les exposants et définitions ont été recoupés sur plusieurs résultats de recherche
  convergents mais jamais lus en primaire — `confiance` bridée à moyenne pour `E-MOD-014` en
  conséquence.
- **Texte intégral de Farley & Gonzalez (1993/1996), et l'échantillon exact des 0.1–135 kg
  inter-espèces.** Même blocage. Les exposants 0.67/0.61 ne sont donc pas vérifiés à la source
  primaire — c'est un point de fragilité direct pour `E-MOD-015`, qui sert lui-même de base à la
  critique de `E-MOD-018`.
- **Un chiffre publié de coût de calcul (pas/s) pour un flex/deformable MuJoCo, Isaac PhysX soft
  body, ou Drake FEM implicite, appliqué à une géométrie comparable à une lame de pied.** Aucune
  source archivée cette vague ne chiffre ce point ; `C-SIM-007` (`research/blade/findings/sim.md`)
  propose un protocole de mesure (20 lignes, jamais exécuté) mais reste une prédiction non
  falsifiée, spécifique au plant DASH-01, pas une mesure générale du domaine.
- **Logiciel dédié PRBM/elastica en licence libre réellement mature pour une lame composite**
  (type PyElastica ou équivalent) : mentionné dans les résultats de recherche mais aucun paquet
  n'a été installé ni testé cette vague — seulement une piste, pas une évaluation.
