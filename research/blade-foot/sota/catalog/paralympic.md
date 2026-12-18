> **Status (added 2026-12-18):** working catalogue of the state of the art, kept as it was written. The conclusions are in [`../REPORT.md`](../REPORT.md).
> **Date of the study:** 2026-09-16 to 2026-09-22. **Language:** French.
> **Where things are now:** The cited documents belong to third parties and are not published: the names `sources/…` are listed with their addresses in [`SOURCES.md`](../SOURCES.md). The working files `CONTRADICTIONS.md`, `OPEN_QUESTIONS.md`, `factcheck.md` and the briefs are not published.

# Catalogue — ce qui court en compétition paralympique, et ce que la compétition a produit
# comme connaissance publique sur les lames

Agent `PAR`. IDs `E-PAR-NNN`. Sources archivées dans `research/blade-sota/sources/` sous le
préfixe `PAR-NNN`.

**Note de vocabulaire.** Les lames de sprint et de saut en longueur documentées ici courent aux
**Jeux Paralympiques**, aux Championnats du monde de World Para Athletics (WPA), et dans les
compétitions WPA sanctionnées — **jamais aux Jeux Olympiques**, à une exception près : Oscar
Pistorius a couru le 400 m et le relais 4×400 m aux **Jeux Olympiques de Londres 2012** (épreuve
valide), après que le Tribunal Arbitral du Sport (TAS/CAS) a annulé son exclusion en 2008
(`E-PAR-009`). Markus Rehm n'a lui jamais obtenu cette autorisation (`E-PAR-012`, `E-PAR-020`
[corrigé depuis `E-PAR-018`/`E-PAR-022`, renvois faux, `factcheck.md` E-FCK-008]) et
n'a donc jamais concouru aux Jeux Olympiques. Dans tout le reste de ce fichier, « Jeux » sans
qualificatif désigne les Jeux Paralympiques.

**Note d'intégrité d'archive.** Deux fichiers hérités de la vague précédente portent un nom de
fichier trompeur par rapport à leur contenu réel : `PAR-014` est étiqueté « Weyand-Bundle
counterpoint » mais son contenu archivé est une page de challenge Cloudflare vide, et l'URL
cible en réalité l'article *Counterpoint*, dont les auteurs réels sont Kram, Grabowski, McGowan,
Brown & Herr (pas Weyand & Bundle, qui sont les auteurs du *Point*, l'article opposé du même
débat). `PAR-015` est étiqueté « Steeper Catapult IFU » mais le document est la notice
d'instructions du **Freedom Innovations Catapult Running Foot** — Steeper n'apparaît nulle part
dans le texte. Les deux corrections sont documentées dans les entrées correspondantes ci-dessous
et n'ont pas été maquillées.

---

## Règlement — World Para Athletics et World Athletics

### E-PAR-001 — World Athletics Mechanical Aids Regulations (2022)
- **quoi** : `règlement`
- **origine** : World Athletics (ex-IAAF), approuvé par le Council le 10 mars 2022, effectif le
  25 mars 2022
- **url** : document PDF World Athletics, « Mechanical Aids Regulations »
- **archive** : `sources/PAR-001_world-athletics-mechanical-aids-regs_2024.pdf` (+ `PAR-001.txt`
  extrait par `pdftotext -layout`) — consulté le 2026-09-16, retraité le 2026-09-21
- **chiffres** : délai de dépôt de dossier ≥ 24 semaines avant la première compétition visée
  (Reg. 4.1.5) ; `NOT DOCUMENTED` pour tout seuil chiffré de raideur ou de masse — le règlement
  ne fixe aucune limite mécanique directe, seulement une procédure d'évaluation au cas par cas
- **prix** : sans objet
- **applicabilité DASH-01** : `nulle` — procédure d'éligibilité humaine, aucun analogue robot
- **confiance** : haute
- **détail** :
  Ce règlement encadre l'usage d'une « Mechanical Aid » (prothèse passive, y compris *running
  specific*) par un athlète en situation de handicap qui veut concourir **contre des athlètes
  valides** dans une compétition World Athletics — c'est le texte qui a régi Pistorius (2012) et
  qui régit la tentative de Leeper. Reg. 3.3.1 : le fardeau de la preuve est sur World Athletics,
  qui doit démontrer, **selon la balance des probabilités**, qu'un « avantage compétitif global »
  existe, en comparant la performance de l'athlète avec sa prothèse à la performance qu'il aurait
  sans handicap et sans la prothèse — comparaison contrefactuelle, pas empirique directe. Ce
  renversement du fardeau de la preuve est la conséquence directe de la décision TAS Leeper 2020
  (`E-PAR-023b`), qui avait jugé illégale l'ancienne version faisant peser la preuve sur
  l'athlète. Reg. 4.1.1 : un athlète à double amputation doit fournir son évaluation **MASH**
  (`E-PAR-002b`) établie par World Para Athletics **avant** de déposer son dossier auprès de World
  Athletics — le règlement valide, donc importe la définition MASH sans la redéfinir. Reg. 4.1.2 :
  le dossier doit inclure marque et modèle de la prothèse, réglages, données de tests
  physiologiques/biomécaniques si disponibles.
- **contredit** : —

### E-PAR-002 — World Para Athletics Rules and Regulations 2024, Rule 6.12/6.13 — usage des prothèses de course
- **quoi** : `règlement`
- **origine** : World Para Athletics (WPA), édition mars 2024
- **url** : PDF officiel WPA « Rules and Regulations 2024 »
- **archive** : `sources/PAR-002_world-para-athletics-rules-regs_2024.pdf` (6.5 Mo) +
  `PAR-002.txt` (extrait complet, 635 ko) — consulté le 2026-09-16
- **chiffres** : classes visées T/F61-64 (Rule 6.12), T/F42-44 pour les orthèses optionnelles
  (Rule 6.13) ; `NOT DOCUMENTED` — les critères d'imputation détaillés (longueur de moignon,
  amplitude articulaire) pour T61-64 sont dans les *WPA Classification Rules and Regulations*, un
  document séparé, non archivé ici
- **prix** : sans objet
- **applicabilité DASH-01** : `nulle` — règle d'éligibilité humaine par classe de handicap
- **confiance** : haute
- **détail** :
  Rule 6.12.1 : les athlètes T/F61-64 (déficience de membre inférieur avec différence de longueur
  de jambe) **peuvent** porter une ou des prothèses de jambe pour équilibrer et symétriser le
  mouvement — la prothèse est explicitement qualifiée d'« extension du corps de l'athlète ».
  Rule 6.12.1(a) : en piste, un T61-64 **doit** terminer la course avec sa/ses prothèse(s), sous
  peine de disqualification — donc pas de course pieds nus après chute de lame. Rule 6.12.2 :
  seules les classes T/F**61-62** (amputation bilatérale) sont soumises à la hauteur maximale
  MASH ; **T63-64 (amputation unilatérale) n'ont pas de plafond MASH**, seulement l'obligation
  symétrique 6.12.1. Commentaire officiel après Rule 6.13.3 (historique important) : « jusqu'au
  1er janvier 2018, les classes T/F42-44 incluaient à la fois des athlètes concourant avec
  prothèse et sans — des constats récents indiquent que l'usage de la prothèse peut procurer un
  avantage de performance en épreuves de piste. » C'est le règlement lui-même qui documente que
  la classification a été resserrée en 2018 **en réaction directe** au débat scientifique
  Pistorius/Rehm relaté en `E-PAR-020` [corrigé depuis `E-PAR-021`/`E-PAR-022`, renvoi faux,
  `factcheck.md` E-FCK-008].
- **contredit** : —

### E-PAR-002b — WPA MASH Rules, Annex 1 — formule de hauteur maximale autorisée
- **quoi** : `règlement`
- **origine** : World Para Athletics, MASH Rules, mars 2024 (Annexe du document ci-dessus)
- **url** : identique à E-PAR-002, pages 276-278 du PDF
- **archive** : `sources/PAR-002_world-para-athletics-rules-regs_2024.pdf`, `PAR-002.txt`
  lignes ≈10700-10730 — consulté le 2026-09-16
- **chiffres** — formules officielles, hauteur max. en cm, mesures ISAK (International Society
  for the Advancement of Kinanthropometry) :
  - Déficience sous le genou, hommes : `H_max = -5.272 + 0.998·H_assis + 0.855·cuisse + 0.882·bras + 0.820·avant-bras + 1.91`
  - Déficience sous le genou, femmes : `H_max = -0.126 + 1.022·H_assis + 0.698·cuisse + 0.899·bras + 0.779·avant-bras + 1.73`
  - Déficience au-dessus du genou, hommes : `H_max = -5.857 + 1.116·H_assis + 1.435·bras + 1.189·avant-bras + 2.62`
  - Déficience au-dessus du genou, femmes : `H_max = -4.102 + 0.509·envergure + 0.966·H_assis + 2.14`
  - Dysmélie complexe sans mesure de membre supérieur possible : `H_max = H_assis / 0.52` (hommes),
    `H_max = H_assis / 0.533` (femmes)
  - Dysmélie multiple : formule tirée de Canda A. (2009), *Journal of Anthropology* 28(2):71-82,
    au meilleur R² disponible
- **prix** : sans objet
- **applicabilité DASH-01** : `nulle` — formule anthropométrique humaine, sans équivalent robot ;
  mais **structure intéressante à copier** pour DASH-01 si un jour une contrainte de hauteur
  totale devait être dérivée d'un segment mesuré (ex. hauteur de hanche → hauteur totale visée)
- **confiance** : haute — texte réglementaire officiel, formule reproduite littéralement
- **détail** :
  C'est le document géométrique le plus exploitable de tout le corpus réglementaire : une
  régression linéaire multi-variables, calibrée sur une population de référence, qui fixe une
  hauteur totale maximale à partir de segments corporels mesurables (hauteur assise, cuisse,
  bras, avant-bras ou envergure). La procédure (§3 du corps du texte, hors annexe) impose un
  panel MASH d'au moins 2 personnes certifiées, qui peut être contestée par « MASH Challenge »
  (national ou WPA). C'est précisément cette formule, et son origine anthropométrique (calibrée
  sur une population majoritairement caucasienne/asiatique, cf. `E-PAR-023b`), qui a été au cœur
  du contentieux Leeper 2020.
- **contredit** : voir `CONTRADICTIONS.md` X-PAR-001

### E-PAR-002c — WPA MASH Rules, Annex 3 — procédure de vérification en Call Room
- **quoi** : `règlement`
- **origine** : World Para Athletics, MASH Rules, mars 2024
- **url** : identique à E-PAR-002, pages 280-281 du PDF
- **archive** : `sources/PAR-002_world-para-athletics-rules-regs_2024.pdf`,
  `PAR-002.txt` lignes ≈10770-10815 — consulté le 2026-09-16
- **chiffres** : équipement requis = stadiomètre (fixe ou mural) sur colonne rigide **assez
  étroite pour laisser dépasser l'arrière de la lame derrière la colonne**, pieds à largeur
  d'épaules ; `NOT DOCUMENTED` — tolérance de mesure en mm non chiffrée dans l'extrait
- **prix** : sans objet
- **applicabilité DASH-01** : `nulle`
- **confiance** : haute
- **détail** :
  Détail géométrique concret : la colonne du stadiomètre doit être étroite pour que la partie la
  plus postérieure de la courbure de la lame (les lames en J/C débordent vers l'arrière) puisse
  passer derrière le poteau de mesure sans fausser la lecture — preuve indirecte, dans le
  règlement lui-même, que la forme en J/C des lames de sprint déborde significativement du
  gabarit vertical strict du corps. Si un athlète dépasse son MASH mesuré en Call Room, il est
  déclaré non-partant (DNS, Rule 6.13/6.21).
- **contredit** : —

### E-PAR-002d — WPA Rule 51.10 — records du monde et vérification MASH obligatoire
- **quoi** : `règlement`
- **origine** : World Para Athletics Rules and Regulations 2024, Rule 51 (Records)
- **url** : identique à E-PAR-002
- **archive** : `sources/PAR-002_world-para-athletics-rules-regs_2024.pdf`,
  `PAR-002.txt` lignes ≈9895-9925 — consulté le 2026-09-16
- **chiffres** : sans objet chiffré — règle procédurale
- **prix** : sans objet
- **applicabilité DASH-01** : `nulle`
- **confiance** : haute
- **détail** :
  Note (i) de la Rule 51.10 : tout record du monde ou régional en plein air établi par un
  athlète T61-62 doit être accompagné d'une mesure MASH effectuée en Call Room au moment de la
  performance — la homologation d'un record est donc conditionnée à la conformité géométrique de
  la prothèse, pas seulement au chronométrage. Ceci confirme que la hauteur de la lame est traitée
  par WPA comme une variable de performance à contrôler au même titre que le dopage (contrôle
  anti-dopage systématique exigé par ailleurs pour toute homologation, même règle 51).
- **contredit** : —

### E-PAR-006 — Wikipédia, classification T44 — définition et historique de fusion T43/T44
- **quoi** : `publication`
- **origine** : Wikipédia (anglais), article « T44 (classification) », consulté 2026
- **url** : https://en.wikipedia.org/wiki/T44_(classification)
- **archive** : `sources/PAR-011_wikipedia-t44-classification_2026.html` (+ `PAR-011.txt` extrait)
  — consulté le 2026-09-16
- **chiffres** : surcoût métabolique rapporté pour la marche/course avec amputation unilatérale
  sous le genou ≈ **7 % d'oxygène consommé en plus** par rapport à un coureur sans amputation, à
  distance égale (source secondaire citée dans l'article, non revérifiée à la source primaire)
- **prix** : sans objet
- **applicabilité DASH-01** : `nulle`
- **confiance** : basse — encyclopédie collaborative, chaîne de citations secondaires non
  revérifiées à la source primaire pour chaque chiffre
- **détail** :
  T44 = amputation unilatérale sous le genou, ou fonction modérément réduite d'une ou deux
  jambes ; inclut les classes ISOD historiques A4 et A9. Point historique documenté : à cause
  d'un faible nombre d'engagés, la classe **T43 (amputation bilatérale sous le genou) a été
  fusionnée avec T44 (unilatérale)** — fusion contestée dès 2008 sur le soupçon que les
  bi-amputés avaient un avantage compétitif sur les uni-amputés. Une étude portant sur les
  résultats du 200 m/400 m à Londres 2012 aurait confirmé cet avantage (référence citée mais non
  archivée séparément) — c'est ce constat qui a motivé la création ultérieure des classes T61-64
  et le split T42-44 documenté dans `E-PAR-002`.
- **contredit** : —

---

## Matériel réellement employé — produits, marques, modèles

### E-PAR-007 — Ottobock Sportsline, brochure technique 2024 — gamme 1E90/1E91/1E93/1E95
- **quoi** : `produit`
- **origine** : Ottobock SE & Co. KGaA (Duderstadt, Allemagne), catalogue « Sportsline » 2024
- **url** : brochure PDF Ottobock Sportsline
- **archive** : `sources/PAR-006_ottobock-sportsline-brochure_2024.pdf` (4.2 Mo) + `PAR-006.txt`
  extrait — consulté le 2026-09-16
- **chiffres** (revendication constructeur, catalogue lu, non mesuré indépendamment) :
  - **1E90 Sprinter** (lame de sprint, forme J, ressort carbone) — masse max. utilisateur
    **125 kg** ; masse de la lame **550–675 g** selon catégorie de raideur SPR-1 à SPR-5
  - **1E91 Runner** (course loisir/piste) — masse max. utilisateur **104 kg** ; masse
    **460–585 g** ; hauteur structurelle sous charge ≈ **27 cm**
  - **1E93 Runner junior** — masse max. utilisateur **45 kg** ; masse **170–210 g** ; hauteur
    structurelle sous charge ≈ **16 cm** — c'est le seul produit de **course** pédiatrique
    identifié dans tout le corpus archivé à ce jour ; **harmonisé avec `E-PRD-026`,
    `factcheck.md` E-FCK-024** : le fabricant ne publie **pas** de catégorie de raideur dédiée au
    sprint pour ce modèle précis (colonne « Sprint » = « na » sur les cinq tranches du tableau
    de raideur), donc « produit de sprint » était trop fort — c'est un produit de course
  - **1E95 Challenger** (sports de terrain/court, changements de direction) — masse max.
    utilisateur **110 kg** ; masse ≈ **800 g** ; hauteur système ≈ **156 mm** (taille de référence
    27-28 cm) ; talon réglable par cales
- **prix** : `NOT DOCUMENTED` — brochure technique sans tarif ; catalogue Ottobock ne publie pas de
  prix public, à vérifier auprès d'un revendeur agréé ou d'un centre d'appareillage
- **applicabilité DASH-01** : `à l'échelle près` pour le **1E93 Runner junior** — masse de lame
  170-210 g pour un utilisateur max. 45 kg est l'ordre de grandeur le plus proche trouvé à ce
  jour d'un système déjà commercialisé pour un gabarit léger (DASH-01 : 15 kg, cible ≈ 40 g de
  masse distale par jambe) ; `nulle` pour le 1E90/1E91/1E95, dimensionnés adulte 100-125 kg
- **confiance** : haute pour les chiffres eux-mêmes (lus directement dans le PDF constructeur),
  **moyenne** sur leur transférabilité (revendication constructeur, pas une mesure indépendante)
- **détail** :
  Le 1E90 Sprinter est explicitement présenté comme testé « lors de nombreuses compétitions
  paralympiques » — revendication marketing, pas une liste de podiums précise (contrairement à
  Össur, `E-PAR-013` [corrigé depuis `E-PAR-008`, renvoi faux — `E-PAR-008` est l'étude Beck,
  pas le communiqué Össur, `factcheck.md` E-FCK-008], qui chiffre ses parts de finale). Tous les
  modèles utilisent un « spring
  contour » carbone et sont livrés avec plusieurs semelles interchangeables selon le terrain. Le
  1E93 junior utilise les mêmes adaptateurs standards que le 1E91 adulte (accessoire 4R72, 2R58,
  4R116) — signe que la gamme junior est une réduction d'échelle géométrique de la gamme adulte,
  pas une conception séparée.
- **contredit** : —

### E-PAR-008 — Beck, Taboga & Grabowski (2016), *Characterizing the Mechanical Properties of Running-Specific Prostheses*, PLoS ONE 11(12):e0168298
- **quoi** : `publication`
- **origine** : Owen N. Beck, Paolo Taboga, Alena M. Grabowski — University of Colorado Boulder,
  financé par le consortium BADER (Department of Defense US), 2016
- **url** : https://doi.org/10.1371/journal.pone.0168298
- **archive** : `sources/PAR-008_beck-taboga-grabowski_2016.pdf` + `PAR-008.txt` (extrait
  `pdftotext -layout`) — consulté le 2026-09-16
- **chiffres — MESURÉ**, banc d'essai matériaux, protocole détaillé en §détail :
  - 55 prothèses de course testées : **Össur Flex-Run** (C, catégories 3-7), **Freedom
    Innovations Catapult FX6** (C, catégories 2-7), **Ottobock 1E90 Sprinter** (J, catégories
    1-5), **Össur Cheetah Xtend** (J, catégories 2-7)
  - Raideur linéaire mesurée, gamme complète (Table 2, 55-100 kg, 3 et 6 m/s) : **18.0 à
    42.8 kN/m** selon modèle, masse et vitesse simulée
  - À angle neutre (0°) la raideur est **surestimée de 10 % à 39 %** par rapport à l'angle
    réel du GRF en course à 3 et 6 m/s — donc tester à 0° (protocole Brüggemann 2008) ne
    représente pas la raideur fonctionnelle en course
  - Comparaison directe au protocole Brüggemann et al. 2008 sur le **même modèle** (Össur
    Cheetah) : protocole Brüggemann (0°, 1500 N, 1 m/min) → **34.2 kN/m** ; protocole Beck et al.
    (25°, 2724 N, 100 N/s) → **29.2 kN/m** — même objet physique, deux protocoles, deux valeurs
    différentes
  - Hystérèse mesurée : lames en C ≈ **5.14 % ± 0.70 %** ; lames en J ≈ **4.28 %** ; retirer la
    semelle caoutchouc réduit l'hystérèse de **42 %** (la semelle explique près de la moitié de
    l'énergie dissipée)
  - Pour comparaison, la littérature citée indique qu'un talon biologique restitue l'équivalent
    de **241 % de l'énergie stockée** à 2.8 m/s (génération active de puissance par les muscles,
    pas seulement restitution passive) contre **63-95 %** pour une lame passive — chiffres de
    littérature reportés par les auteurs, pas mesurés dans cette étude
- **prix** : sans objet
- **applicabilité DASH-01** : `analogique` — attention d'unité : ces raideurs sont des raideurs
  **linéaires** (N/m, compression axiale du pied prothétique testé en banc de flexion), pas des
  raideurs **rotationnelles** de cheville (N·m/rad, le référentiel utilisé dans
  `research/blade-sota/00_BRIEF_SOTA.md` §5 pour DASH-01, 10²-10³ N·m/rad). Convertir l'un en
  l'autre exige une hypothèse de bras de levier effectif, **non fournie par cette étude** —
  voir `OPEN_QUESTIONS.md`
- **confiance** : haute — mesure indépendante, protocole publié, données brutes disponibles
  (Creative Commons CC0)
- **détail** : voir chiffres ci-dessus ; article Open Access, banc de test rotatif avec système
  de rouleau à faible friction, angle de test simulant 3 et 6 m/s, semelle fournie par le
  fabricant testée avec et sans. Position des auteurs : neutre méthodologique — l'article ne
  prend pas parti dans le débat Pistorius/Rehm, il documente une lacune (les fabricants ne
  publient pas la raideur en kN/m, seulement des catégories subjectives 1-7) et fournit l'outil
  de mesure indépendant qui manquait.
- **contredit** : voir `CONTRADICTIONS.md` X-PAR-002 (comparaison Brüggemann 2008 vs Beck 2016
  sur le même modèle Cheetah)

### E-PAR-009 — TAS/CAS 2008/A/1480, Pistorius v. IAAF, sentence du 16 mai 2008 — ÉCHEC déclaré, corrigé partiellement par E-PAR-027
- **quoi** : `publication`
- **origine** : Tribunal Arbitral du Sport (TAS/CAS), formation Hunter (président), Rivkin,
  Rochat
- **url** : https://jurisprudence.tas-cas.org (page rendue en JavaScript, texte intégral non
  récupérable par `curl`)
- **archive** : `sources/PAR-009_cas-2008-a-1480-pistorius-v-iaaf_2008_FAILED.html` — ÉCHEC
  déclaré à la vague précédente (2026-09-16), confirmé à nouveau le 2026-09-21 : nouvelle
  tentative `curl` sur le lien PDF direct
  (`https://jurisprudence.tas-cas.org/shared documents/1480.pdf`) retourne la même page HTML
  rendue en JavaScript (10 300 octets, identique à l'échec initial), pas un PDF
- **chiffres** : `NOT DOCUMENTED` par cette source — voir `E-PAR-027` pour un résumé partiel
  obtenu par une autre voie
- **prix** : sans objet
- **applicabilité DASH-01** : `nulle`
- **confiance** : basse (source non lue directement, contenu reconstitué via `E-PAR-027` et la
  littérature secondaire `E-PAR-016`, `E-PAR-022`, `E-PAR-025`, `E-PAR-026`)
- **détail** :
  Ce qui est établi de façon indirecte mais convergente (voir `E-PAR-027`) : la sentence annule
  la décision IAAF du 14 janvier 2008 qui qualifiait les prothèses « Cheetah » de Pistorius de
  dispositif technique procurant un avantage au sens de la Rule 144.2(e) IAAF. Le TAS a jugé que
  l'IAAF n'avait pas démontré, selon la balance des probabilités, un avantage net global — faute
  de preuve suffisante d'avantage métabolique (consommation d'oxygène similaire à vitesse
  sous-maximale) et faute de preuve de l'effet biomécanique net. Ce qui n'a **pas** pu être
  vérifié par la lecture directe : le détail des mesures biomécaniques produites par
  Brüggemann et al. devant le panel, les chiffres exacts cités dans la sentence elle-même. À
  chercher : version PDF mise en cache par `web.archive.org`, ou base **jusmundi.com** (bloquée
  en HTTP 403 lors de cette vague) ou **arbitrationlaw.com** avec accès abonnement complet.
- **contredit** : —

### E-PAR-010 — Annonce eBay, Ottobock 1E90 d'occasion — ÉCHEC déclaré (HTTP 403)
- **quoi** : `produit`
- **origine** : vendeur tiers non identifié, eBay
- **url** : annonce eBay 1E90 (URL exacte non récupérable, capture bloquée)
- **archive** : `sources/PAR-010_ebay-1e90-listing-403_2026.html` — ÉCHEC déclaré (HTTP 403 au
  premier essai, confirmé non recontourné à cette vague : ni cache Google, ni
  `web.archive.org` tentés faute de temps disponible pour cette piste secondaire)
- **chiffres** : `NOT DOCUMENTED`
- **prix** : `NOT DOCUMENTED` — cherché sur eBay directement (403) ; à retenter via
  `web.archive.org/web/*/ebay.com/*1E90*` ou un agrégateur de recherche eBay tiers
- **applicabilité DASH-01** : `nulle`
- **confiance** : basse (rien lu)
- **détail** : Échec non contourné. La seule information disponible est le nom de fichier
  hérité, qui indique une tentative de documenter un prix d'occasion pour un 1E90 Sprinter
  (`E-PAR-007`). Aucune substitution trouvée à ce jour pour une occasion Ottobock 1E90
  spécifiquement — les articles de coût généralistes (`E-PAR-016`, `E-PAR-017`) ne citent pas de
  prix d'occasion.
- **contredit** : —

### E-PAR-011 — Athletics at the 2024 Summer Paralympics – Men's 100 metres T64 (Wikipédia)
- **quoi** : `publication`
- **origine** : Wikipédia (anglais), sourcé sur les PDF officiels Paralympics.org
- **url** : https://en.wikipedia.org/wiki/Athletics_at_the_2024_Summer_Paralympics_%E2%80%93_Men%27s_100_metres_T64
- **archive** : `sources/PAR-024_wikipedia-t64-100m-paris2024_2024.html` + `PAR-024.txt` extrait
  — consulté le 2026-09-16
- **chiffres** :
  - Record du monde avant la compétition : Johannes Floors (GER) **10.54 s**, Dubaï,
    10 novembre 2019
  - Record paralympique avant la compétition : Johannes Floors (GER) **10.79 s**, Tokyo,
    30 août 2021
  - **Finale Paris 2024 (2 septembre 2024)** : 1. Sherman Guity (CRC) **10.65 s** (record
    personnel) ; 2. Maxcel Amo Manu (ITA) 10.76 s ; 3. Felix Streng (GER) 10.77 s ; 4. Johannes
    Floors (GER) 10.85 s ; 5. Jonnie Peacock (GBR) 10.91 s ; 6. Hunter Woodhall (USA) 10.96 s ;
    7. Olivier Hendriks (NED) 11.15 s ; 8. Alan Oliveira (BRA) 11.22 s. Vent : +0.2 m/s
- **prix** : sans objet
- **applicabilité DASH-01** : `nulle`
- **confiance** : moyenne — encyclopédie collaborative mais sourcée directement sur les feuilles
  de résultats officielles Paralympics.org citées en référence, donc traçable
- **détail** :
  Aucun modèle de lame n'est mentionné dans cette page (Wikipédia liste les résultats, pas
  l'équipement). Le modèle porté par Guity et les autres finalistes est documenté séparément par
  `E-PAR-012` (communiqué Össur) — c'est la mise en regard des deux sources qui permet
  d'affirmer quel matériel a réellement gagné cette course, pas cette source seule.
- **contredit** : —

### E-PAR-012 — Wikipédia, Markus Rehm — carrière, records, historique de classification
- **quoi** : `publication`
- **origine** : Wikipédia (anglais), article « Markus Rehm »
- **url** : https://en.wikipedia.org/wiki/Markus_Rehm
- **archive** : `sources/PAR-018_wikipedia-markus-rehm_2026.html` + `PAR-018.txt` extrait —
  consulté le 2026-09-16
- **chiffres** :
  - Record du monde de sa catégorie en longueur : **8.72 m**, Rhede (Allemagne), juin 2023 —
    améliore son propre record antérieur de **8.62 m** (Championnats d'Europe WPA, Bydgoszcz,
    2021)
  - Record IPC (à l'époque) établi à Doha 2015 : **8.40 m** — distance qui aurait suffi à
    remporter l'or aux JO de Londres 2012, Beijing 2008 et Athènes 2004 (comparaison rapportée
    par la source, non revérifiée par calcul indépendant)
  - Meilleure performance F44 à Londres 2012 : **7.35 m** (record du monde à l'époque de sa
    classe)
  - Résultat de l'étude université de Cologne (citée, non archivée séparément — probablement
    liée à l'équipe de `E-PAR-021`, mêmes auteurs Willwacher/Brüggemann/Potthast, Cologne) :
    la prothèse serait un **désavantage** en course d'élan mais un **avantage** à l'impulsion,
    sans avantage net global — conclusion utilisée par l'IAAF pour refuser sa qualification à
    Rio 2016
- **prix** : sans objet
- **applicabilité DASH-01** : `nulle`
- **confiance** : moyenne — encyclopédie collaborative, chiffres de record vérifiables par
  ailleurs (recoupés avec `E-PAR-021`)
- **détail** :
  Historique de classification documenté par la page elle-même, cohérent avec `E-PAR-002` et
  `E-PAR-006` : Rehm a concouru en **F42/44** (Londres 2012), puis **T44** (Rio 2016), puis
  **T64** (Tokyo 2020, Paris 2024) — la reclassification T44→T64 suit exactement le split
  réglementaire de janvier 2018 documenté dans `E-PAR-002`. Banni des Championnats d'Europe
  valides 2014 (jugé avantage déloyal, jambe amputée 3-4 cm plus longue que la jambe naturelle
  du fait de la lame) ; titre allemand 2014/2015 maintenu sur le plan sportif mais non
  homologué pour le classement fédéral valide.
- **contredit** : —

### E-PAR-013 — Communiqué Össur, Team Össur aux Championnats du monde para-athlétisme 2024 (Kobe)
- **quoi** : `publication`
- **origine** : Össur hf. (Reykjavik), communiqué du 30 mai 2024
- **url** : page « News » ossur.com
- **archive** : `sources/PAR-012_ossur-press-release-paris2024_2024.html` + `PAR-012.txt` extrait
  — consulté le 2026-09-16. **Correction de nom de fichier** : le fichier porte
  « paris2024 » mais le contenu réel concerne les **Championnats du monde WPA de Kobe (Japon),
  30 mai 2024** — une compétition différente de Paris 2024 (Jeux Paralympiques, août-septembre
  2024). Les deux existent et se recoupent (mêmes athlètes), mais ne pas confondre les deux
  événements.
- **chiffres** (revendication du fabricant, communiqué de presse, non vérifiée par un tiers
  indépendant) :
  - Team Össur + ambassadeurs : **14 médailles** à Kobe 2024 (5 or, 6 argent, 3 bronze), 1 nouveau
    record du monde
  - **7 des 8 finalistes** du 100 m T64 hommes portaient une lame Cheetah
  - **Tous les 7 concurrents** de la finale longueur T64 femmes portaient une lame Cheetah
  - **Tous les 5 finalistes** du 200 m T64 femmes portaient une lame Cheetah
  - **9 des 13 concurrents** de la longueur T64 hommes portaient une lame Cheetah ; les 4 autres
    concouraient sans prothèse
  - Marlene van Gansewinkel (NED) : record du monde 200 m T64 femmes, **25.73 s** (première femme
    amputée sous les 26 s)
- **prix** : sans objet
- **applicabilité DASH-01** : `nulle`
- **confiance** : moyenne — chiffre de médailles vérifiable, mais le comptage « qui porte quelle
  lame » vient du fabricant lui-même, intéressé à revendiquer la position dominante ; pas de
  liste indépendante consultée pour confirmer chaque paire finaliste/modèle
- **détail** :
  C'est la source la plus directe trouvée à ce jour sur **quel modèle court réellement en
  finale mondiale** — mais c'est une revendication commerciale, pas un audit indépendant du
  matériel porté. Cette proportion (7/8, 9/13, 5/5) est plausible et cohérente avec la position
  de marché largement documentée d'Össur sur le segment T61-64, mais devrait être recoupée
  avec des photos de finale ou des listes d'équipement fédérales pour confirmation
  `confiance: haute`.
- **contredit** : —

### E-PAR-014 — Össur Cheetah / Flex-Run, page produit — ÉCHEC déclaré (page rendue en JavaScript)
- **quoi** : `produit`
- **origine** : Össur hf.
- **url** : ossur.com, pages produit Cheetah / Flex-Run
- **archive** : `sources/PAR-013_ossur-cheetah-flexfoot_2026.html` — ÉCHEC confirmé à cette
  vague : fichier extrait ne contient que 6 lignes de navigation (« Prosthetics », « Bracing &
  Supports », etc.), aucun contenu produit — piège JavaScript documenté au
  `00_BRIEF_SOTA.md` §6
- **chiffres** : `NOT DOCUMENTED` par cette source
- **prix** : `NOT DOCUMENTED`
- **applicabilité DASH-01** : `nulle`
- **confiance** : basse
- **détail** : Non contourné à cette vague — la voie de contournement prévue par le brief
  (chercher un PDF constructeur — *Instructions for Use*, fiche technique) n'a pas été tentée
  spécifiquement pour le Cheetah/Flex-Run adulte dans cette vague, faute de temps ; l'IFU
  Ottobock (`E-PAR-007`) et l'IFU Freedom Innovations (`E-PAR-015`) [renvoi à un ID inexistant
  `E-PAR-010b` corrigé, `factcheck.md` E-FCK-008] montrent que cette voie fonctionne en général
  pour d'autres fabricants. À refaire : chercher
  « Össur Flex-Run Instructions for Use PDF » ou « Össur Cheetah Xtend catalogue technique ».
- **contredit** : —

### E-PAR-015 — Freedom Innovations Catapult Running Foot, Instructions for Use (référence R-720-165 Rev. D)
- **quoi** : `produit`
- **origine** : Freedom Innovations LLC (Irvine, Californie, USA)
- **url** : notice IFU constructeur, référence produit FX6/FX7
- **archive** : `sources/PAR-015_steeper-catapult-ifu_2022.pdf` + `PAR-015.txt` extrait —
  consulté le 2026-09-16. **Correction d'attribution** : le nom de fichier hérité attribue ce
  document à « Steeper », un fabricant britannique différent (connu pour la gamme Momentum) ;
  le texte intégral identifie sans ambiguïté « Freedom Innovations foot modules » comme
  fabricant (ligne « Freedom Innovations foot modules are manufactured to fit industry standard
  pyramids »). Steeper n'apparaît nulle part dans le document. L'entrée ci-dessous corrige
  l'attribution ; le nom de fichier n'a pas été renommé pour préserver la correspondance
  d'archive de la vague précédente.
- **chiffres** :
  - Livré avec 3 « PowerSpring » interchangeables : souple, moyen, ferme — le moyen est monté
    en usine par défaut ; changement en 6 étapes avec clé Torx Plus fournie
  - Hauteur à ajouter en alignement banc : jusqu'à **25 mm** de plus que le côté sain, chaussure
    portée, pour compenser la compression verticale dynamique
  - Rotation externe transverse additionnelle recommandée : **5°**
  - `NOT DOCUMENTED` — masse du module, plage de masse utilisateur, prix : absents de cette IFU
    (document d'assemblage/alignement, pas fiche technique commerciale)
- **prix** : `NOT DOCUMENTED`
- **applicabilité DASH-01** : `analogique` — le principe de raideur interchangeable par pièce
  amovible (« PowerSpring » soft/medium/firm) est directement transposable en conception : une
  lame à raideur réglable par échange d'un élément secondaire plutôt que par changement de la
  lame entière
- **confiance** : haute pour le contenu lu, la correction d'attribution du fabricant est
  vérifiée directement dans le texte
- **détail** : Ce même produit (« Catapult FX6 ») est aussi celui mesuré indépendamment par
  `E-PAR-008` (Beck et al. 2016), qui documente sa raideur en kN/m — cette IFU et cette étude se
  complètent : l'une donne la procédure de montage et de réglage, l'autre la caractérisation
  mécanique indépendante du même objet.
- **contredit** : —

---

## Coûts — estimations de presse et de revendeurs, pas des prix catalogue

### E-PAR-016 — Align Prosthetics, article « Running Blades & Sports Prosthetics: Types, Fitting & Costs » (2026)
- **quoi** : `publication`
- **origine** : Align Prosthetics (clinique australienne), article de blog commercial
- **url** : page « Running Blades & Sports Prosthetics » alignprosthetics.com.au
- **archive** : `sources/PAR-016_alignprosthetics-cost-article_2026.html` + `PAR-016.txt` extrait
  — consulté le 2026-09-16
- **chiffres** : `NOT DOCUMENTED` pour la mécanique — article de vulgarisation commerciale
- **prix** : **8 000 à 30 000+ AUD** pour une lame de course — entrée de gamme récréative
  ≈ 8 000-12 000 AUD, lame de compétition élite > 25 000 AUD — étiquette **`estimation de
  presse`** (article commercial d'une clinique, pas un devis ni un tarif catalogue constructeur)
- **applicabilité DASH-01** : `nulle` — budget DASH-01 = 500 CHF matière + fabrication
  (`00_BRIEF_SOTA.md` §5). **Converti explicitement, `factcheck.md` E-FCK-007** : 8 000 AUD ≈
  4 400–4 800 CHF, 30 000 AUD ≈ 16 500–18 000 CHF (taux 0.55–0.60, 2026) — soit **≈9–34×** le
  budget, et non « 15-60× » comme écrit initialement sans conversion de devise
- **confiance** : basse sur le prix (fourchette commerciale non vérifiable indépendamment,
  possiblement gonflée pour justifier le marché du financement NDIS australien mentionné dans
  l'article)
- **détail** : L'article mentionne que le financement **NDIS** (National Disability Insurance
  Scheme australien) peut couvrir une lame de course sous justification d'objectifs sportifs —
  donc le prix affiché n'est pas nécessairement payé cash par l'utilisateur final, ce qui
  complique toute lecture directe du prix comme coût réel.
- **contredit** : —

### E-PAR-017 — Amputee Care Center, page « Sports prosthesis cost information »
- **quoi** : `publication`
- **origine** : Amputee Care Center (clinique néerlando-belge), page commerciale
- **url** : page coûts amputeecarecenter.com/be ou .nl
- **archive** : `sources/PAR-017_amputeecarecenter-cost-blog_2026.html` + `PAR-017.txt` extrait
  — consulté le 2026-09-16
- **chiffres** : `NOT DOCUMENTED` pour la mécanique
- **prix** — étiquette **`estimation de presse`** (page commerciale d'une clinique avec devis
  personnalisé annoncé, pas un tarif fixe) :
  - Prothèse de sport basique : à partir de **≈ 1 000 EUR**
  - Prothèse de sport avancée/sur-mesure : jusqu'à **≈ 20 000 EUR ou plus**
  - Prothèse de course dédiée : entrée de gamme **≈ 9 400 EUR**, jusqu'à **≈ 15 000 EUR ou plus**
    selon type (tibiale/fémorale) et raideur de la lame
  - Prothèse aquatique : **≈ 6 852 EUR TTC** en moyenne
  - Remboursement partiel possible via l'assurance maladie belge complémentaire, néerlandaise de
    base (limitée aux prothèses fonctionnelles) ou via le fonds néerlandais « Uniek Sporten »
- **applicabilité DASH-01** : `nulle` — même écart d'ordre de grandeur qu'`E-PAR-016` par
  rapport au budget de 500 CHF
- **confiance** : basse-moyenne — la page précise elle-même que les prix affichés sont
  « seulement indicatifs » et qu'un devis personnalisé est toujours nécessaire
- **détail** : **Reformulé, `factcheck.md` E-FCK-007** : la « convergence » annoncée entre cette
  source (EUR) et `E-PAR-016` (AUD, converti en CHF ci-dessus ≈4 400–18 000 CHF) n'avait pas été
  vérifiée dans une devise commune. Une fois convertie, cette source (9 400–15 000+ EUR ≈
  8 900–14 200 CHF) et `E-PAR-016` (≈4 400–18 000 CHF) restent des **ordres de grandeur
  compatibles après conversion**, mais ce sont deux sources commerciales non indépendantes
  (deux cliniques, pas deux mesures) — à traiter comme telles, pas comme une double confirmation.
- **contredit** : —

---

## Corpus scientifique — le débat Pistorius/Rehm/Leeper, mesuré et argumenté

### E-PAR-018 — Kram, Grabowski, McGowan, Brown & Herr (2010), *Counterpoint: Artificial legs do not make artificially fast running speeds possible*, J. Appl. Physiol. 108(4):1012-1014
- **quoi** : `publication`
- **origine** : Rodger Kram (Univ. Colorado Boulder), Alena M. Grabowski, Craig P. McGowan,
  Mark B. Brown, Hugh M. Herr (MIT Media Lab) — 2010
- **url** : DOI 10.1152/japplphysiol.01238.2009a
- **archive** : tentative directe `PAR-014` a échoué (page Cloudflare, voir note d'intégrité
  en tête de fichier) ; substitut archivé :
  `sources/PAR-025_mit-medialab-counterpoint-2010_2026.html` (page de publication du MIT Media
  Lab, résumé + citation complète) — consulté le 2026-09-21
- **chiffres — ARGUMENTÉ, pas mesuré dans cette source secondaire** : les auteurs identifient
  trois contraintes mécaniques qui bornent la vitesse de course humaine — cadence de
  repositionnement du membre, distance parcourue par le corps pendant l'appui, force appliquée
  au sol relative au poids du corps — et soutiennent qu'« augmenter artificiellement l'une de
  ces variables au-delà des limites imposées par la biologie humaine créerait un avantage
  artificiel », concluant qu'il n'y a pas de preuve que les prothèses de Pistorius fassent cela.
  Aucun chiffre biomécanique individuel n'a pu être extrait de ce résumé — seul l'article
  complet (non accessible cette vague) contient les données chiffrées
- **prix** : sans objet
- **applicabilité DASH-01** : `nulle` — débat d'éligibilité humaine
- **confiance** : basse sur le contenu détaillé (résumé secondaire, pas l'article primaire),
  haute sur l'attribution d'auteurs et la position générale (recoupée par `E-PAR-022`)
- **détail** :
  Position des auteurs : **il n'y a pas de preuve suffisante** que les prothèses procurent un
  avantage global — position **opposée** à celle de Weyand & Bundle (`E-PAR-026`) dans le même
  débat point-contrepoint du même numéro de revue. Herr et Grabowski ont ensuite fourni une
  expertise pro bono en faveur de Leeper (`E-PAR-023b`), montrant la continuité de leur position
  sur 10 ans.
- **contredit** : `CONTRADICTIONS.md` X-PAR-003 (vs `E-PAR-026`, Weyand & Bundle)

### E-PAR-019 — Weyand & Bundle (2009), *Point: Artificial limbs do make artificially fast running speeds possible*, J. Appl. Physiol. — rapporté via communiqué SMU/ScienceDaily
- **quoi** : `publication`
- **origine** : Peter Weyand (Southern Methodist University), Matthew Bundle (University of
  Wyoming), analyse rendue publique le 19 novembre 2009 ; source directe non accessible cette
  vague, contenu rapporté par un communiqué de l'institution de Weyand
- **url** : DOI 10.1152/japplphysiol.01238.2009 (article primaire non archivé cette vague,
  bloqué par Cloudflare comme `E-PAR-018`) ; communiqué relayé :
  sciencedaily.com/releases/2009/11/091117184539.htm
- **archive** : `sources/PAR-026_sciencedaily-pistorius-advantage_2009.html` + `PAR-026.txt`
  extrait — consulté le 2026-09-21
- **chiffres — revendication des auteurs, rapportée par leur propre institution, pas lue dans
  l'article primaire** :
  - Les lames permettraient à Pistorius de repositionner ses membres **15.7 % plus rapidement**
    que cinq des plus récents recordmen du 100 m
  - Pistorius atteindrait les mêmes vitesses de sprint en appliquant **20 % moins de force au
    sol** que des coureurs à jambes intactes
  - Les forces musculaires requises seraient réduites à **moins de la moitié** des niveaux à
    jambes intactes
  - Avantage de vitesse de sprint global estimé à **15-30 %**, soit **≈ 10 s ou plus** sur un
    400 m par rapport à une prothèse qui se comporterait comme une jambe intacte
- **prix** : sans objet
- **applicabilité DASH-01** : `nulle`
- **confiance** : basse — chiffres rapportés par l'université de l'auteur (source institutionnelle
  favorable), pas lus dans la publication à comité de lecture elle-même ; à corroborer par
  lecture directe de l'article si accessible via une autre voie (bibliothèque institutionnelle,
  Sci-Hub non utilisé conformément aux règles d'archivage licite)
- **détail** :
  Position des auteurs : **avantage net et majeur** en faveur de Pistorius, directement
  attribuable à la masse réduite et à la raideur des lames sous le genou. Les auteurs eux-mêmes
  reconnaissent dans ce communiqué que leurs conclusions étaient tenues confidentielles depuis
  environ un an et demi avant publication, pour des raisons de calendrier de publication — un
  délai qui a laissé le débat public incomplet pendant la période où Pistorius se qualifiait pour
  Londres 2012.
- **contredit** : `CONTRADICTIONS.md` X-PAR-003 (vs `E-PAR-018`, Kram/Grabowski/McGowan/Brown/Herr)

### E-PAR-020 — Scientific American (2016), *Blade Runners: Do High-Tech Prostheses Give Runners an Unfair Advantage?*
- **quoi** : `publication`
- **origine** : Larry Greenemeier, Scientific American, 5 août 2016
- **url** : scientificamerican.com/article/blade-runners-do-high-tech-prostheses-give-runners-an-unfair-advantage
- **archive** : `sources/PAR-022_scientificamerican-bladerunners_2016.html` + `PAR-022.txt`
  extrait — consulté le 2026-09-16
- **chiffres — rapportés de tiers, pas mesurés par cette source** :
  - Tests post-CAS 2008 conduits au Rice University Locomotion Laboratory : Pistorius aurait
    utilisé **17 % moins d'énergie** que des sprinters élite à jambes intactes, et **21 % moins
    de temps** pour repositionner ses jambes entre deux appuis
  - Weyand & Bundle (SMU/Univ. Montana) interprètent ces résultats comme un avantage pouvant
    représenter jusqu'à **7 secondes** sur un 400 m
  - Rehm, en juillet 2016, n'a pas pu prouver l'absence d'avantage de sa prothèse et n'a donc
    pas obtenu l'autorisation IAAF pour Rio 2016
- **prix** : sans objet
- **applicabilité DASH-01** : `nulle`
- **confiance** : basse-moyenne — journalisme scientifique de synthèse, cite les positions des
  deux camps nommément (Weyand/Bundle d'un côté ; Herr, Grabowski, Kram de l'autre) mais ne
  fournit pas les données primaires
- **détail** :
  Article utile surtout pour la **synthèse des positions et des filiations académiques** : il
  nomme explicitement les deux équipes en désaccord scientifique persistant depuis 2008/2009 et
  situe le cas Rehm 2016 dans la continuité directe du cas Pistorius 2008 — le désaccord n'a
  jamais été résolu entre les deux équipes de recherche, seulement tranché juridiquement
  (favorablement à l'athlète) par le TAS à chaque fois.
- **contredit** : —

### E-PAR-021 — Willwacher, Funken, Heinrich, Müller, Hobara, Grabowski, Brüggemann & Potthast (2017), *Elite long jumpers with below the knee prostheses approach the board slower, but take-off more effectively than non-amputee athletes*, Scientific Reports 7:16058
- **quoi** : `publication`
- **origine** : Steffen Willwacher et al., German Sport University Cologne + collaborateurs
  (dont Alena Grabowski, Univ. Colorado, et Hiroaki Hobara) — étude sur Markus Rehm, 2017
- **url** : https://doi.org/10.1038/s41598-017-16383-5 (Nature Scientific Reports, Open Access)
- **archive** : `sources/PAR-021_willwacher-et-al_2017.html` + `PAR-021.txt` extrait — consulté
  le 2026-09-16
- **chiffres — MESURÉ**, capture de mouvement + plateformes de force sur athlètes réels lors
  d'essais de longueur en conditions de compétition/entraînement :
  - Meilleur athlète avec amputation sous le genou (BKA — vraisemblablement Rehm) : vitesse
    maximale de sprint **0.66 m/s (6.2 %) plus lente** que le meilleur athlète non-amputé de
    l'échantillon, pour une **performance en longueur quasi identique** (7.96 m vs 7.92 m)
  - En moyenne : athlètes BKA **9.38 m/s** (8.89-9.98 m/s) vs non-amputés **10.15 m/s**
    (9.46-10.64 m/s), soit **7.6 % plus lent** en moyenne (p = 0.11 — non significatif au seuil
    conventionnel)
  - Distance moyenne en longueur : BKA **7.26 ± 0.77 m** vs non-amputés **7.27 ± 0.45 m** —
    quasi identique malgré la vitesse d'approche plus faible
  - Travail positif au genou et sous le genou à l'impulsion : le meilleur BKA produit **37 %
    (1.27 J/kg) de plus** que la moyenne des non-amputés, et **12 % (0.50 J/kg) de plus** que le
    meilleur non-amputé (PR 8.52 m) — interprété comme la signature d'un retour d'énergie
    élastique supérieur à ce qu'une jambe biologique peut apporter au même geste
  - Avantage chiffré à l'impulsion pour le meilleur BKA : **≥ 0.13 m** (estimation conservative,
    régression multiple R² = 0.94, comparée à un corridor ±3 écarts-types de coureurs non-amputés
    de classe mondiale) à **0.49 m** (comparaison directe à la moyenne de l'échantillon local,
    IC95 % [0.34, 0.64])
  - Angle de collision au sol : ≈ **11°** en sprint contre ≈ **17°** en impulsion de longueur,
    pour BKA et non-amputés confondus
- **prix** : sans objet
- **applicabilité DASH-01** : `analogique` — c'est la meilleure donnée quantitative disponible
  sur le compromis vitesse d'approche/efficacité de restitution d'un pied-lame en tâche
  dynamique réelle, transposable en ordre de grandeur au dimensionnement d'une lame de robot
  bondissant, mais échelle humaine (masse corporelle 60-90 kg), pas 15 kg
- **confiance** : haute — mesure directe multi-instrumentée (cinématique + dynamique), publiée
  en Open Access avec méthode explicite, mais **n = 1** pour le "meilleur athlète BKA" (les
  résultats les plus spectaculaires reposent sur un seul individu, pas un échantillon)
- **détail** :
  Position des auteurs : **prudente et conditionnelle**. Ils ne concluent pas à un avantage
  global systématique — ils documentent une **technique différente** (plus grand retour
  d'énergie élastique acceptable à l'impulsion) qui compense une vitesse d'approche plus faible,
  et recommandent que les athlètes BKA et non-amputés concourent dans des **catégories
  séparées** en longueur, précisément parce que les stratégies motrices diffèrent
  structurellement, pas parce qu'une catégorie serait strictement supérieure à l'autre. Ceci
  correspond exactement à l'issue réglementaire effective documentée par `E-PAR-002`/`E-PAR-012`
  (Rehm en T64 séparé, jamais qualifié pour les Jeux Olympiques).
- **contredit** : nuance `CONTRADICTIONS.md` X-PAR-002 — les résultats de vitesse maximale de
  sprint plus faible en BKA sont cohérents avec un désavantage en course pure, ce qui complique
  toute affirmation simple d'« avantage global » du côté Weyand/Bundle (`E-PAR-019`)

### E-PAR-023 — Lexology, résumé de la sentence TAS Leeper v. World Athletics (2020) — ÉCHEC déclaré
- **quoi** : `publication`
- **origine** : Lexology (agrégateur juridique), résumé d'un cabinet d'avocats non identifié
  dans le nom de fichier
- **url** : lexology.com, article sur la sentence CAS Leeper 2020
- **archive** : `sources/PAR-023_cas-leeper-lexology_2020_FAILED.html` — ÉCHEC déclaré à la
  vague précédente (2026-09-16), non recontourné à cette vague ; contournement réussi par voie
  alternative, voir `E-PAR-023b`
- **chiffres** : `NOT DOCUMENTED` par cette source
- **prix** : sans objet
- **applicabilité DASH-01** : `nulle`
- **confiance** : basse (rien lu)
- **détail** : Échec conservé tel quel ; substitution complète par `E-PAR-023b` (PR Newswire),
  qui couvre le même événement avec citations directes des parties.
- **contredit** : —

### E-PAR-023b — PR Newswire, communiqué de Winston & Strawn LLP sur la sentence TAS Leeper v. World Athletics (26 octobre 2020)
- **quoi** : `publication`
- **origine** : Winston & Strawn LLP (cabinet représentant Blake Leeper, pro bono), communiqué
  de presse diffusé sur PR Newswire
- **url** : prnewswire.com, communiqué du 26 octobre 2020
- **archive** : `sources/PAR-023b_cas-leeper-prnewswire_2020.html` + `PAR-023b.txt` extrait —
  consulté le 2026-09-16 (contournement réussi de l'échec Lexology `E-PAR-023`)
- **chiffres** : sans objet chiffré — texte juridique et argumentatif
- **prix** : sans objet
- **applicabilité DASH-01** : `nulle`
- **confiance** : moyenne pour les faits de procédure (recoupés avec `E-PAR-001`, qui documente
  le changement réglementaire consécutif), **basse** pour les caractérisations qualitatives
  (« racialement discriminatoire », etc.) — c'est un communiqué de l'avocat de la partie qui a
  eu partiellement gain de cause, donc une source clairement partiale sur l'interprétation,
  fiable seulement sur les citations verbatim qu'elle rapporte
- **détail** :
  Fait de procédure central (recoupé et confirmé par `E-PAR-001`, Reg. 3.3-3.4) : le TAS a
  **invalidé la règle World Athletics** qui faisait peser sur l'athlète handicapé la charge de
  prouver l'**absence** d'avantage compétitif global, jugeant cette règle illégale et
  discriminatoire — c'est directement ce qui a produit le renversement de charge de la preuve
  documenté dans le règlement 2022 (`E-PAR-001`). **Mais** le même panel a maintenu l'exclusion
  de Leeper des compétitions valides au motif que ses prothèses, réglées à une hauteur
  supérieure à sa **MASH** (`E-PAR-002b`), le faisaient courir à une taille jugée « non
  naturelle ». Argument de la défense de Leeper, rapporté ici comme **argumenté, pas mesuré** :
  la formule MASH aurait été calibrée exclusivement sur des données de proportions corporelles
  de sujets caucasiens et asiatiques, sans inclure d'athlètes afro-descendants — un déséquilibre
  d'échantillon que les propres experts de World Athletics auraient reconnu (citation rapportée :
  « il n'est pas connu si les équations sont prédictives de la stature dans d'autres
  populations »). Hugh Herr (déjà `E-PAR-018`) et Alena Grabowski (déjà `E-PAR-008`, `E-PAR-021`)
  ont fourni une expertise pro bono en faveur de Leeper dans cette procédure — continuité de
  position sur plus de 10 ans, à noter sans trancher.
- **contredit** : `CONTRADICTIONS.md` X-PAR-001 (fiabilité inter-populationnelle de la formule
  MASH, `E-PAR-002b`)

### E-PAR-027 — arbitrationlaw.com, résumé/sommaire de la sentence TAS 2008/A/1480 Pistorius v. IAAF
- **quoi** : `publication`
- **origine** : ArbitrationLaw.com (base de données juridique commerciale), page de résumé de
  la sentence, sommaire ouvert sans abonnement
- **url** : arbitrationlaw.com/library/arbitration-cas-2008a1480-pistorius-v-iaaf-award
- **archive** : `sources/PAR-027_arbitrationlaw-cas1480-summary_2008.html` + `PAR-027.txt`
  extrait — consulté le 2026-09-21 (contournement partiel de l'échec `E-PAR-009`)
- **chiffres** : `NOT DOCUMENTED` — le sommaire disponible sans abonnement ne contient qu'un
  résumé (« headnote »), pas le texte intégral de la sentence ni les chiffres biomécaniques
  produits en audience
- **prix** : sans objet
- **applicabilité DASH-01** : `nulle`
- **confiance** : moyenne — texte officiel de résumé juridique, mais partiel (le corps complet
  de la sentence reste payant/non accédé)
- **détail** :
  Sommaire retenu : « [...] où il n'y a pas de preuve suffisante d'un avantage métabolique en
  faveur d'un athlète handicapé — un double-amputé utilisant une prothèse — du fait que l'athlète
  handicapé utilise les mêmes quantités d'oxygène que les coureurs valides à une vitesse de
  course sous-maximale, et [où il n'y a] pas de preuve que les effets biomécaniques de l'usage de
  ce dispositif prothétique particulier donnent à l'athlète un avantage sur les autres athlètes
  ne l'utilisant pas, l'athlète handicapé ne peut pas être exclu de concourir dans des événements
  internationaux sanctionnés par l'IAAF aux côtés d'athlètes valides. » Composition du panel
  confirmée : Prof. Martin Hunter (président, Royaume-Uni), David W. Rivkin (USA),
  Jean-Philippe Rochat (Suisse). Ce résumé confirme, sans les chiffrer, l'existence des deux
  tests centraux (métabolique et biomécanique) au cœur de la décision — cohérent avec les
  chiffres rapportés indirectement par `E-PAR-020` et `E-PAR-022` (tests Rice University).
- **contredit** : —

---

## Brevet — procédé de fabrication réellement divulgué publiquement

### E-PAR-022 — Brevet US 9,907,676 B2 (Össur hf.), *Prosthetic Foot with Hybrid Layup*
- **quoi** : `publication`
- **origine** : Ragnar Örn Gunnarsson, Christophe G. Lecomte, Benedikt Skúlason — cessionnaire
  Össur hf. — priorité 2012-07-06, publication US20160000582A1 le 2016-01-07, délivré comme
  US9907676B2
- **url** : patents.google.com/patent/US9907676B2
- **archive** : `sources/PAR-019_google-patents-ossur-hybrid-layup_2016.html` + `PAR-019.txt`
  extrait — consulté le 2026-09-16
- **chiffres — divulgué publiquement par le brevet, à traiter comme une revendication de
  brevet, pas comme une mesure indépendante tierce** :
  - Composition d'un exemple de drapage hybride chiffré : **56 % fibre de carbone / 44 % fibre
    de verre**, section cœur en carbone entre deux sections de fibre de verre à **22 % chacune**
  - Test de flexion 3 points (essai ASTM D790-10), plaque composite de **240 mm** de portée,
    **≈ 8.5 mm** de large ; épaisseur de couche unidirectionnelle **0.15 mm**, épaisseur de
    couche tissée (« cloth ») **0.25 mm**
  - Comparaison directe sur pied prothétique complet (Fig. 6) : rupture à **≈ 5300 N** pour un
    drapage 100 % fibre de carbone, contre **≈ 7100 N** pour le drapage hybride carbone/verre —
    soit **+34 %** de force à rupture pour une raideur globale revendiquée comme
    « généralement identique »
  - Mode de rupture qualitativement différent revendiqué : le carbone seul rompt en morceaux
    séparés ; l'hybride carbone/verre rompt par **délaminage** (le cœur carbone casse, les
    couches de verre externes maintiennent le pied en un seul morceau)
  - Fibres de verre utilisées nommément : **E-Glass** (tissée) et **S-Glass**
- **prix** : sans objet
- **applicabilité DASH-01** : `analogique` — c'est la source la plus concrète et publique
  trouvée sur un **procédé de fabrication réel de lame commerciale** (proportions de matériaux,
  épaisseurs de pli, protocole d'essai normalisé). Directement exploitable comme point de
  départ méthodologique pour un drapage hybride carbone/verre à l'échelle DASH-01, même si les
  dimensions et charges du brevet sont dimensionnées adulte
- **confiance** : haute pour le texte du brevet lui-même (document public, lu intégralement) ;
  **moyenne** sur la validité des chiffres de performance, qui sont des revendications du
  déposant dans son propre document, non vérifiées par un laboratoire indépendant tiers
- **détail** :
  C'est un exemple direct de ce qui est **rendu public par obligation légale** (le brevet doit
  divulguer suffisamment pour être reproductible, c'est sa contrepartie au monopole
  d'exploitation), par opposition au reste du savoir-faire industriel Össur (séquence de
  drapage exacte par modèle et par catégorie de raideur commerciale, paramètres de cuisson,
  fournisseur exact de préimprégné) qui reste un **secret industriel non documenté
  publiquement** — aucune des sources de ce catalogue ne donne la recette de drapage exacte
  d'un Cheetah Xtend ou d'un Flex-Run commercial, seulement ce brevet plus général sur le
  principe hybride carbone/verre. Le brevet précise explicitement que l'objectif du drapage
  hybride est d'obtenir une résistance accrue à **rigidité globale comparable** — donc un design
  qui découple partiellement résistance et raideur, ce qu'une lame monomatériau en carbone pur
  ne permet pas aussi facilement.
- **contredit** : —

---

## OUVERT — cherché sans rien trouver

- **Prix catalogue ou devis pour un Ottobock 1E90/1E91/1E93, un Össur Cheetah/Flex-Run, ou un
  Freedom Innovations Catapult.** Aucun des trois fabricants ne publie de tarif public dans les
  documents archivés (brochure Ottobock, IFU Freedom Innovations, page Össur en échec). Piste :
  contacter un centre d'appareillage agréé, ou chercher des devis publiés dans des dossiers de
  financement participatif (GoFundMe) d'athlètes amateurs, une source parfois utilisée pour ce
  type de prix dans la littérature de vulgarisation.
- **Séquence de drapage exacte, paramètres de cuisson (température, durée, pression autoclave)
  et fournisseur de préimprégné pour un modèle commercial nommé (Cheetah Xtend, Flex-Run, 1E90
  Sprinter).** Le brevet Össur (`E-PAR-022`) documente un principe général, pas une recette
  produit. C'est un résultat en soi : **cette information est un secret industriel non publié**,
  contrairement à la géométrie et aux propriétés mécaniques globales (mesurées par des tiers,
  `E-PAR-008`, `E-PAR-021`) qui, elles, sont publiques.
- **Fréquence de remplacement / durée de vie en cycles d'une lame de compétition.** Aucune des
  sources archivées ne chiffre un nombre de cycles à rupture en fatigue, une durée de vie en
  mois/années d'entraînement, ou une politique de garantie au-delà de la garantie standard 12
  mois mentionnée dans l'IFU Freedom Innovations (`E-PAR-015`).
- **Contenu complet et chiffré des sentences TAS 2008/A/1480 (Pistorius) et TAS Leeper 2020,**
  au-delà des résumés/communiqués obtenus. Les deux pages officielles TAS/CAS sont rendues en
  JavaScript et non capturables par `curl` (`E-PAR-009`, `E-PAR-023`). Piste : `web.archive.org`,
  ou une base juridique universitaire (HeinOnline, Kluwer Arbitration) avec accès institutionnel
  EPFL.
- **Article primaire complet de Weyand & Bundle (2009) et de Kram et al. (2010).** Les deux sont
  bloqués par Cloudflare sur journals.physiology.org ; seuls des résumés/communiqués secondaires
  ont pu être archivés (`E-PAR-019`, `E-PAR-018`). Piste : accès bibliothèque EPFL à
  Journal of Applied Physiology, ou PubMed Central si une version en libre accès existe.
