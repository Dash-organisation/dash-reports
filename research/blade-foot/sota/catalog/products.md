> **Status (added 2026-12-18):** working catalogue of the state of the art, kept as it was written. The conclusions are in [`../REPORT.md`](../REPORT.md).
> **Date of the study:** 2026-09-16 to 2026-09-22. **Language:** French.
> **Where things are now:** The cited documents belong to third parties and are not published: the names `sources/…` are listed with their addresses in [`SOURCES.md`](../SOURCES.md). The working files `CONTRADICTIONS.md`, `OPEN_QUESTIONS.md`, `factcheck.md` and the briefs are not published.

# Catalogue produits — lames élastiques achetables (agent PRD)

Toutes les entrées suivent le gabarit `CONTRACT_SOTA.md` §1. Numérotation continue `E-PRD-NNN`.
Pour les entrées 001–018, l'ID d'entrée correspond au préfixe de l'archive source `PRD-0NN`
déjà présente sur disque avant cette vague (héritage de la tentative interrompue). Les
entrées 019 et suivantes sont soit des produits distincts extraits d'un même document
multi-produits déjà archivé (catalogues SPS et Fillauer), soit de nouvelles archives numérotées
`PRD-019` et au-delà.

---

### E-PRD-001 — Ottobock 1E90 Sprinter
- **quoi** : `produit`
- **origine** : Ottobock, Instructions for Use, mise à jour 2024-03-13
- **url** : `NOT DOCUMENTED` — URL perdue à l'archivage (IFU multilingue, PDF constructeur sans URL unique capturée) [corrigé selon convention, `factcheck.md` E-FCK-026]
- **archive** : `sources/PRD-001_ottobock-1e90-sprinter_2024.pdf` (+ `.txt` extrait) — consulté le 2026-09-16
- **chiffres** : 5 catégories de raideur SPR-1 à SPR-5 ↔ masse corporelle. Course courte
  distance : SPR-1 40–52 kg, SPR-2 53–63 kg, SPR-3 64–79 kg, SPR-4 80–95 kg, SPR-5 96–111 kg.
  Course longue distance : SPR-1 40–59 kg … SPR-5 103–118 kg (plage élargie vers le bas).
  Masse de la lame : 550 g (SPR-1) à 650 g (SPR-5). Masse corporelle max déclarée : 118 kg (SPR-5).
- **prix** : `NOT DOCUMENTED` — cherché dans l'IFU (aucun prix, normal pour ce type de document),
  à chercher chez un revendeur agréé ou via devis Ottobock.
- **applicabilité DASH-01** : nulle pour la catégorie basse (borne SPR-1 = 40 kg, robot = 15 kg,
  facteur ~2.7×) — mais **la course longue distance SPR-1 descend explicitement à 40 kg**, ce
  qui reste hors plage. Utile comme référence de raideur haut de gamme, pas comme achat direct.
- **confiance** : haute (IFU officiel, lu intégralement en `.txt`)
- **détail** : Lame de sprint carbone monobloc, fixation pyramide, socket sport recommandé avec
  décalage vertical -10 à -15 mm. Le tableau SPR est répété dans 15+ langues dans le même PDF,
  valeurs identiques partout (contrôle de cohérence effectué). Pas de version pédiatrique
  documentée dans cette IFU — voir E-PRD-005/E-PRD-025 pour le pendant junior (1E93).
- **contredit** : —

---

### E-PRD-002 — SPS (Southern Prosthetic Supply) — catalogue pédiatrique, entrée ombrelle
- **quoi** : `fournisseur` (catalogue papier de distributeur nord-américain, multi-marques)
- **origine** : Southern Prosthetic Supply (SPS), catalogue produit 2024, section Pediatrics p.657–663
- **url** : https://estore.spsco.com (catalogue PDF, page de renvoi générique — pas d'URL produit individuelle, catalogue multi-produits)
- **archive** : `sources/PRD-002_spsco-pediatrics-catalog_2024.pdf` (+ `.txt`) — consulté le 2026-09-16
- **chiffres** : voir entrées détaillées E-PRD-019 à E-PRD-022 pour les produits individuels
  qu'il contient (Freedom Innovations Defender, Össur Flex-Foot Junior, Össur Flex-Run Junior,
  Trulife Child's Play, WillowWood P-POD).
- **prix** : `NOT DOCUMENTED` — catalogue de distributeur professionnel B2B, aucun prix affiché
  dans les 3739 lignes de texte extrait (vente sur compte prothésiste uniquement).
- **applicabilité DASH-01** : directe pour le sous-ensemble pédiatrique — **c'est le document le
  plus important trouvé pour l'axe prioritaire de cette campagne** : plusieurs produits qu'il
  liste couvrent explicitement 9–24 kg de masse patient, encadrant les 15.1 kg du robot.
  Vente via prothésiste uniquement (distributeur B2B, pas de vente directe au public).
- **confiance** : haute (catalogue officiel du distributeur, lu intégralement en `.txt`)
- **détail** : Ce fichier est traité comme une bibliothèque de sources plutôt qu'un produit
  unique : chaque pied/lame qu'il documente est une entrée séparée ci-dessous, toutes citant
  cette même archive. SPS revend au moins Ossur, Freedom Innovations, Trulife, WillowWood,
  Kingsley, Fillauer pour la gamme pédiatrique — cf. table des matières interne p.696–698.
- **contredit** : —

---

### E-PRD-003 — Fillauer Obsidian DM (version pédiatrique)
- **quoi** : `produit`
- **origine** : Fillauer, « Lower Extremity » catalogue technique 2024
- **url** : `NOT DOCUMENTED` — URL perdue à l'archivage (catalogue PDF constructeur, pas d'URL produit unique capturée) [corrigé selon convention, `factcheck.md` E-FCK-026]
- **archive** : `sources/PRD-003_fillauer-lower-extremity-catalog_2024.pdf` (+ `.txt`) — consulté le 2026-09-16
- **chiffres** : Pied K3/K4, technologie « Dynamic Carbon Composite ». Version pédiatrique :
  masse patient jusqu'à 56 kg (124 lbs), masse du pied 240 g, hauteur de montage 16 cm (6.3 in).
  Table de commande par tranche de masse, **la plus basse commence à 14–18 kg** (réf. 175-140-5A),
  puis 19–23 kg (175-140-4A), 24–29 kg, 30–37 kg, 38–46 kg, 47–56 kg. Version adulte (comparaison) :
  jusqu'à 150 kg, masse 550 g, hauteur 27.3 cm.
- **prix** : `NOT DOCUMENTED` — catalogue technique sans tarifs.
- **applicabilité DASH-01** : à l'échelle près — **la catégorie la plus basse (14–18 kg) encadre
  directement les 15.1 kg du robot**. Foot to socket-only, pas un composant de course pure
  (K3/K4 dynamic response, plus proche de la marche/course de loisir que du sprint), mais c'est
  la borne basse en masse la plus documentée avec référence produit exacte trouvée à ce stade.
- **confiance** : haute (catalogue officiel, tableau lu intégralement)
- **détail** : Split-toe sole, STF Technology, garantie 12 mois, essai patient possible. Existe
  aussi une gamme « AllPro » et « Pediatric Formula » du même fabricant, encore plus basses en
  masse (voir E-PRD-023 et E-PRD-024, 23–33 kg et 14–20 kg respectivement) — Fillauer a donc
  au moins trois familles de pieds couvrant la tranche 14–33 kg.
- **contredit** : —

---

### E-PRD-004 — eBay, annonce Ottobock 1E93 — ÉCHEC
- **quoi** : `fournisseur` (marché d'occasion)
- **origine** : eBay, annonce non identifiée (URL perdue dans la page d'erreur)
- **url** : (page d'erreur eBay, URL de l'annonce non recouvrable depuis l'archive)
- **archive** : `sources/PRD-004_ebay-ottobock-1e93_2026.html` (1832 octets, page d'erreur) — consulté le 2026-09-16
- **chiffres** : `NOT DOCUMENTED`
- **prix** : `NOT DOCUMENTED` — page bloquée, aucun prix lu.
- **applicabilité DASH-01** : nulle (échec, aucune donnée)
- **confiance** : basse (rien n'a pu être lu)
- **détail** : `curl` renvoie une page "Error Page | eBay" générique, sans code 403 explicite
  dans le corps mais avec un comportement de blocage anti-bot caractéristique (page 4xx custom,
  `noindex,nofollow`). Tentative unique dans cette vague. **À refaire** : passer par un User-Agent
  de navigateur complet avec cookies de session, ou chercher l'annonce équivalente via
  `web.archive.org` ou un agrégateur de petites annonces (ex. `worthpoint.com` pour l'historique
  eBay). Le marché d'occasion des pieds prothétiques pédiatriques reste donc **non documenté**
  dans cette campagne — piste ouverte, voir `OPEN_QUESTIONS.md`.
- **contredit** : —

---

### E-PRD-005 — Ottobock 1E93 « Runner junior » — page marketing (voir E-PRD-025 pour les chiffres)
- **quoi** : `produit`
- **origine** : Ottobock, page produit ottobock.com/en-us, consultée 2026
- **url** : https://www.ottobock.com/en-us/product/pimcore/1E93-60985
- **archive** : `sources/PRD-005_ottobock-1e93-runner-junior_2026.html` (342 Ko) — consulté le 2026-09-16
- **chiffres** : Page rendue côté serveur avec JSON-LD exploitable pour le texte marketing, mais
  **aucun chiffre technique** (pas de masse, pas de catégorie de raideur) : uniquement « conçu
  pour les enfants jusqu'à environ 13 ans », raideur du ressort carbone réglable par le
  prothésiste en glissant l'adaptateur. Seul document lié utile : « Declaration of Conformity »
  (PDF réglementaire, sans données techniques).
- **prix** : `NOT DOCUMENTED` — champ prix du site conditionné à une connexion professionnelle
  (`"price_placeholder":"Prices not available with your permission..."`), rien n'a pu être lu.
- **applicabilité DASH-01** : `à l'échelle près` — confirmé produit pertinent mais cette page
  précise ne documente pas les chiffres ; **voir E-PRD-025** pour le tableau masse↔raideur
  effectivement trouvé sur la boutique Ottobock US.
- **confiance** : moyenne (page authentique mais sans données quantitatives)
- **détail** : Ceci est exactement le piège n°1 du brief : page produit qui ne contient que du
  texte marketing malgré un rendu HTML complet (pas un problème JS ici, plutôt un choix
  éditorial de ne pas afficher les caractéristiques techniques sur cette page précise). La
  déclaration de conformité est archivée en lien mais n'a pas été téléchargée séparément
  (hors périmètre : document réglementaire sans données de sélection).
- **contredit** : —

---

### E-PRD-006 — Össur Cheetah Junior (revendu par PrimeCare)
- **quoi** : `produit`
- **origine** : Össur (fabricant), page revendeur PrimeCare Prosthetics & Orthotics, 2026
- **url** : `NOT DOCUMENTED` — URL perdue à l'archivage (page produit PrimeCare, aucune URL canonique dans le fichier archivé) [corrigé selon convention, `factcheck.md` E-FCK-026]
- **archive** : `sources/PRD-006_primecare-cheetah-junior_2026.html` (113 Ko) — consulté le 2026-09-16
- **chiffres** : Capacité de charge jusqu'à 55 kg (121 lbs). Niveaux d'amputation couverts :
  transtibial, transfémoral, désarticulation de genou, désarticulation de hanche. Construction
  carbone, montage postérieur du socket, semelle Nike intégrée, étanche (IP-rated).
  **Aucune borne basse de masse patient documentée.**
- **prix** : `NOT DOCUMENTED` — page « Got Questions? Schedule a consultation » sans tarif affiché.
- **applicabilité DASH-01** : `analogique` — plage haute connue (55 kg) mais borne basse absente ;
  ne permet pas de conclure que ce produit couvre 15 kg.
- **confiance** : basse — le texte de cette page revendeur a un style fortement promotionnel et
  répétitif (« proportional response engineering », etc.) qui ressemble à du contenu généré/
  reformulé plutôt qu'à une fiche technique Össur copiée telle quelle. À re-vérifier sur une
  source Össur directe si possible.
- **détail** : Aucun numéro de référence produit (SKU) trouvé dans cette page. Le nom
  « Cheetah Junior » suggère la filiation avec le Cheetah Xtend adulte (lame de sprint C-shape
  carbone), mais la conversion technique n'est pas confirmée ici.
- **contredit** : —

---

### E-PRD-007 — Freedom Innovations Nitro Running Foot — ÉCHEC PARTIEL
- **quoi** : `produit`
- **origine** : Freedom Innovations, page produit freedom-innovations.com/nitro/
- **url** : https://www.freedom-innovations.com/nitro/
- **archive** : `sources/PRD-007_freedom-innovations-nitro_2026.md` — tentative 2026-09-16, échec documenté
- **chiffres** : Via résumé `WebSearch` uniquement (non lu directement) : capacité annoncée
  365 lbs (166 kg) ; existence d'un « short profile » pour petits utilisateurs/enfants, **sans
  plage de masse associée retrouvée**.
- **prix** : `NOT DOCUMENTED`
- **applicabilité DASH-01** : nulle sur la donnée retenue (166 kg, très hors plage) ; le
  « short profile » enfant est une piste non quantifiée, donc non exploitable en l'état.
- **confiance** : basse — chiffre non lu directement, seulement vu dans un résumé d'outil de
  recherche. Ne pas propager comme fait établi.
- **détail** : Deux tentatives `WebFetch`/`curl` ont échoué (timeout, HTTP:000). Pas de passage
  par `web.archive.org` tenté faute de temps dans la vague précédente. **À refaire** :
  `web.archive.org/web/2026*/freedom-innovations.com/nitro`.
- **contredit** : —

---

### E-PRD-008 — Uukha Alpha (branches d'arc recurve, ILF)
- **quoi** : `produit` (lame non prothétique — branche d'arc)
- **origine** : Uukha (fabricant français), revendu par Bogensportwelt (Allemagne)
- **url** : https://www.bogensportwelt.de/Limbs-UUKHA-Alpha-ILF-20-40-lbs
- **archive** : `sources/PRD-008_uukha-alpha-bogensportwelt_2026.html` (1.08 Mo) — consulté le 2026-09-16
- **chiffres** : Matériau : 70 % fibre de carbone, 30 % fibre de verre, technologie propriétaire
  « Monolith Carbon » (préimprégné unidirectionnel moulé CNC). Profil de lame « U5 » pour une
  courbe force-allonge linéaire (revendication constructeur, **pas de courbe chiffrée trouvée**).
  Longueur avec riser 25 in : 66 in (short) / 68 in (medium) / 70 in (long) / 72 in (extra long).
  Force au posé (« draw weight ») : gamme référencée 20–40 lbs (9–18 kg-force à l'allonge standard,
  conversion non documentée dans cette source — l'unité lbs ici est déjà une force, pas une masse).
- **prix** : 475,00 € — **prix revendeur lu** sur la page Bogensportwelt, archivée. Délai :
  jusqu'à 12 semaines si commande spéciale au fabricant (Asie/Amérique), stock variable.
- **applicabilité DASH-01** : `analogique` — une branche d'arc est une lame élastique en
  porte-à-faux, non conçue pour de la flexion cyclique à haute fréquence comme un pied de course,
  mais le principe structurel (stratifié carbone/verre en U profilé) est directement transposable
  à un exercice de conception. Le couple force-allonge exact n'est pas documenté ici.
- **confiance** : moyenne (prix et matériau lus directement ; conversion force-allonge absente)
- **détail** : Système ILF (International Limb Fitting), standard universel de fixation sur
  riser d'arc recurve — donc une lame interchangeable et démontable par design, intéressante
  comme référence d'interface mécanique. Pas de donnée de raideur en N/m ou de flèche en mm.
- **contredit** : —

---

### E-PRD-009 — Levitate Forever / Running Blade (EVERSA fiberglass)
- **quoi** : `produit`
- **origine** : Levitate Technology ApS (Danemark), article détaillé publié par AmputeeStore, 2026
- **url** : https://amputeestore.com/blogs/amputee-life/levitate-prosthetic-feet-active-lifestyle [récupérée depuis l'URL canonique de l'archive, `factcheck.md` E-FCK-026]
- **archive** : `sources/PRD-009_amputeestore-levitate_2026.html` (274 Ko) — consulté le 2026-09-16
- **chiffres** : Gamme Forever : 4 pieds (LP, 6", 7", 9"), hauteurs de montage 15.2 / 18 / 22 cm,
  hauteur de talon 1 cm sur les trois versions à talon. Forever LP couvre K2–K4 (vs K3–K4 pour
  les autres). Matériau EVERSA™ (composite fibre de verre propriétaire, **pas de carbone**),
  **revendication constructeur relayée par un article commercial** (AmputeeStore), non une mesure
  indépendante : testé à 2 millions de cycles de charge selon ISO, protocole ISO non identifié
  [étiquette ajoutée, `factcheck.md` E-FCK-012]. Gamme Running Blade : Blade 8" et Blade 10",
  correspondance recommandée avec Forever 7"/9" via adaptateur « Quick Change ». Code de
  remboursement US : L5981 (PDAC-approved) pour le Forever.
- **prix** : USD 2 240 — **estimation de presse** (article dit « at the time of writing, priced
  at »), pour le pied Forever, pas pour la Running Blade elle-même (prix de la lame non trouvé
  dans cette source).
- **applicabilité DASH-01** : `analogique` — approche matériau intéressante (fibre de verre
  plutôt que carbone, revendiquée plus progressive à basse cadence) mais aucune borne de masse
  patient basse documentée dans cet article.
- **confiance** : moyenne (article journalistique détaillé, mais pas une fiche technique
  constructeur — pas de tableau catégorie/masse Levitate trouvé directement)
- **détail** : Fondateur Lasse Madsen, amputé transfémoral adolescent, ingénieur formé avec la
  Technical University of Denmark. Argument marketing : rendre les prothèses actives
  accessibles financièrement (positionné moins cher que la concurrence carbone).
- **contredit** : —

---

### E-PRD-010 — Rock West Composites — plaques et panneaux composites (matière première)
- **quoi** : `fournisseur` (matériau brut, pas un pied prothétique)
- **origine** : Rock West Composites (USA), catalogue en ligne, 2026
- **url** : https://www.rockwestcomposites.com/plates-panels [récupérée depuis l'URL canonique de l'archive, `factcheck.md` E-FCK-026]
- **archive** : `sources/PRD-010_rockwest-plates-panels_2026.html` (916 Ko) — consulté le 2026-09-16
- **chiffres** : Large gamme de plaques carbone/fibre de verre en stock, prix et dimensions
  lus directement (structure `dataLayer` JS de la page, GA4 e-commerce). Exemples :
  plaque carbone standard modulus 12"×12"×3/32" — 35,99 USD ; plaque carbone unidirectionnelle
  484, 8 plis (0,45,90,135)s, 0.100"/2.5 mm — 104,99 USD ; plaque fibre de verre G-10/FR-4
  12"×12"×1/8" — 27,99 USD ; plaque carbone haute température 1/4" (Tg 402°F) — 3 060,99 USD ;
  pack échantillons plaques — 7,99 USD. Gamme complète va de 0.03" à 3/4" d'épaisseur.
- **prix** : tous les montants ci-dessus sont des **prix catalogue lus** directement sur la page
  (JSON e-commerce intégré au HTML archivé), en USD, hors frais de port.
- **applicabilité DASH-01** : `directe` pour un usage « découpe et stratification soi-même » —
  c'est la voie la plus concrète trouvée dans ce catalogue pour usiner une lame sur mesure sans
  passer par un fabricant de prothèses. Pas de raideur en flexion (module E) donnée par plaque
  dans les extraits lus, seulement l'épaisseur et l'empilement de plis pour certaines références.
- **confiance** : haute (prix et références lus directement dans les données structurées de la page)
- **détail** : Rock West vend aussi tubes, profilés, carrés, mousse sandwich (Nomex, aluminium),
  tiges pultrudées — catalogue très large pour la fabrication composite amateur/pro. Livraison
  USA principalement ; expédition internationale non vérifiée dans cette archive.
- **contredit** : —

---

### E-PRD-011 — Xiborg Genesis
- **quoi** : `produit`
- **origine** : Xiborg Inc. (Japon), page produit xiborg.jp, 2026
- **url** : https://xiborg.jp (page Genesis, chemin exact non individualisé dans l'archive)
- **archive** : `sources/PRD-011_xiborg-genesis_2026.html` (49 Ko) — consulté le 2026-09-16
- **chiffres** : `NOT DOCUMENTED` — page très pauvre en contenu technique : uniquement un
  paragraphe descriptif (« plate spring made of carbon fiber-reinforced plastic specialized
  for fast running ») et la liste des organisations de développement : Sony Computer Science
  Laboratories, Toray Industries, Toray Carbon Magic, Xiborg, avec les athlètes Jun Haruta,
  Keita Sato, Jyuo Ikeda et le coach Dai Tamesue.
- **prix** : `NOT DOCUMENTED` — pas de vente directe visible, produit apparemment réservé aux
  athlètes affiliés à l'équipe Xiborg (pas un canal commercial standard).
- **applicabilité DASH-01** : `analogique` — référence notable car développée avec un fabricant
  de fibre de carbone industriel (Toray) plutôt qu'un prothésiste classique, mais totalement
  sans chiffres exploitables depuis cette page.
- **confiance** : basse (aucune donnée quantitative)
- **détail** : Xiborg est l'entreprise japonaise fondée par Dai Tamesue (ex-sprinteur) et
  produit aussi la lame « Rabbit » utilisée en compétition paralympique japonaise. Piste à
  creuser via brevets japonais ou publications Toray plutôt que le site web.
- **contredit** : —

---

### E-PRD-012 — Ability Dynamics / RUSH Foot — gamme complète (via page HiPro)
- **quoi** : `fournisseur` (gamme de produits, un fabricant/marque)
- **origine** : Ability Dynamics LLC (racheté par Proteor USA), rushfoot.com, 2026
- **url** : https://rushfoot.com (page HiPro, navigation complète capturée)
- **archive** : `sources/PRD-012_rushfoot-hipro_2026.html` (194 Ko) — consulté le 2026-09-16
- **chiffres** : Matériau distinctif : « glass composite » (fibre de verre, pas carbone),
  revendiqué 3× plus flexible que les prothèses à base de carbone, ne se dégraderait pas comme
  la fibre de carbone en usage intensif (revendication constructeur, non mesurée ici). Gamme
  complète identifiée via le menu de navigation : RUSH RAMPAGE LP, HiPro/RUSH87, RUSH ROVER,
  EVAQ8 Collection, **RUSH Kid**, Chopart/RUSH76, RUSH RAMPAGE, RUSH ROGUE, H2O Collection.
  Pas de chiffres de masse/raideur sur cette page précise (voir E-PRD-013 pour le Rogue2).
- **prix** : `NOT DOCUMENTED` sur cette page.
- **applicabilité DASH-01** : `analogique` — confirme l'existence d'une ligne « RUSH Kid »
  distincte, non explorée en détail dans cette vague (piste ouverte).
- **confiance** : moyenne (gamme confirmée, chiffres absents)
- **détail** : Page saturée de témoignages clients (dizaines de citations d'amputés), peu de
  contenu technique structuré. Le nom "RUSH87" suggère un code historique interne.
- **contredit** : —

---

### E-PRD-013 — Ability Dynamics RUSH ROGUE 2 — Instructions for Use (PEL Supply)
- **quoi** : `produit`
- **origine** : Ability Dynamics LLC, Instructions for Use officielles, republiées par PEL Supply
- **url** : `NOT DOCUMENTED` — URL perdue à l'archivage (PDF IFU hébergé par PEL Supply, distributeur, URL non individualisée) [corrigé selon convention, `factcheck.md` E-FCK-026]
- **archive** : `sources/PRD-013_pelsupply-rushrogue2-ifu_2026.pdf` — consulté le 2026-09-16
- **chiffres** : **Tableau catégorie de raideur ↔ masse ↔ niveau d'activité complet.** Masse
  patient (kg) : Cat 1 = 0–48, Cat 2 = 49–64, Cat 3 = 65–79, Cat 4 = 80–95, Cat 5 = 96–111,
  Cat 6 = 112–127, Cat 7 = 128–143, Cat 8 = 144–159, Cat 9 = 160–166. Quatre niveaux d'activité
  (Low, Moderate, High, High Impact) avec un décalage de catégorie pour « High Impact » (+1 par
  rapport à Low/Moderate/High à masse égale). Masse du pied module : 1039 g (foot module,
  taille 26 cm Cat 4) / 1048 g (EVAQ8) / 883 g (H2O, sans coque ni chaussette). Hauteur de
  montage : 155 mm (22–24 cm) à 171 mm (28–29 cm) selon taille. Talon : 10 mm. Niveau
  fonctionnel Medicare requis : K3 ou supérieur.
- **prix** : `NOT DOCUMENTED` — document réglementaire, pas de tarif.
- **applicabilité DASH-01** : `à l'échelle près` — **la catégorie 1 démarre nominalement à 0 kg**,
  ce qui couvre littéralement 15.1 kg, mais ce « 0 » est très probablement une borne de tableau
  plutôt qu'une validation clinique réelle à cette masse (le produit vise des amputés adultes,
  K3+). Signal fort mais à interroger directement auprès d'Ability Dynamics/Proteor.
- **confiance** : haute (IFU officielle, tableau lu intégralement, cohérent avec le code L
  Medicare mentionné)
- **détail** : Composite « glass composite » avec compression verticale et rotation
  torsionnelle. Existe en 3 variantes : Foot Module standard, EVAQ8 (système sous vide élevé),
  H2O (semelle Vibram intégrée, résistant à l'eau).
- **contredit** : —

---

### E-PRD-014 — Blatchford Elite Blade
- **quoi** : `produit`
- **origine** : Blatchford (Endolite), page produit blatchford.co.uk, 2026
- **url** : https://www.blatchfordmobility.com/en-us/products/feet-ankles/elite-blade [récupérée depuis l'URL canonique de l'archive, `factcheck.md` E-FCK-026]
- **archive** : `sources/PRD-014_blatchford-elite-blade_2026.html` (144 Ko) — consulté le 2026-09-16
- **chiffres** : Masse corporelle max : 365 lb (≈166 kg). Niveau d'activité (échelle UK/NHS) :
  3–4. Gamme de tailles : 22–30 cm. Masse du composant : 1 lb 2 oz (≈510 g). Hauteur de montage :
  7⅞" à 14⅜" (200–365 mm). Hauteur de talon : 10 mm. Code de remboursement UK : VL5987
  (« Elite-style e-carbon foot »).
- **prix** : `NOT DOCUMENTED` — page affiche « Not available for sale in your region », prix
  conditionné à un compte professionnel régional (« Account price »/RRP masqué).
- **applicabilité DASH-01** : nulle (aucune borne basse en masse documentée, produit
  positionné K3–K4 adulte/actif).
- **confiance** : haute (données techniques structurées, lues directement)
- **détail** : « e-carbon foot » avec ressorts indépendants, tige souple extensible réduisant la
  transmission de choc — présenté comme foot « crossover » travail/loisir/sport. Référence
  d'étude clinique citée sur la page : comparaison des e-carbon feet contre pieds à
  microprocesseur sur mobilité (Elite-style = deuxième meilleur niveau derrière microprocesseur).
- **contredit** : —

---

### E-PRD-015 — Composiflex FlexPly® — ressorts composites sur mesure
- **quoi** : `fournisseur` (fabricant de ressorts composites sur devis, pas un catalogue de
  références fixes)
- **origine** : Composiflex Inc. (USA), composiflex.com, 2026
- **url** : https://composiflex.com (page FlexPly Composite Springs)
- **archive** : `sources/PRD-015_composiflex-flexply_2026.html` (106 Ko) — consulté le 2026-09-16
- **chiffres** : `NOT DOCUMENTED` — page 100 % marketing/ingénierie sur devis : « plusieurs
  options d'épaisseur », « raideurs personnalisables en faisant varier la construction
  matériau », « formes personnalisables ». Aucune épaisseur, module ou raideur chiffrée.
- **prix** : `NOT DOCUMENTED` — sur devis uniquement, pas de gamme de prix affichée.
- **applicabilité DASH-01** : `analogique` — fournisseur industriel de ressorts composites
  (aussi actif en aérospatial, radar, défense, médical), donc compétent pour un ressort de
  lame sur mesure, mais sans catalogue standard exploitable directement.
- **confiance** : basse (aucune donnée quantitative, uniquement l'existence du service)
- **détail** : Capacités listées : hand lay-up, autoclave, infusion résine, RTM, moulage presse,
  enroulement filamentaire, usinage composite. C'est un sous-traitant d'ingénierie, pas une
  boutique — cohérent avec la voie « faire concevoir sur mesure » plutôt qu'« acheter sur
  étagère ».
- **contredit** : —

---

### E-PRD-016 — OrthoPets — prothèses animales sur mesure
- **quoi** : `fournisseur` (prothèses vétérinaires custom, pas un produit catalogue)
- **origine** : OrthoPets (USA, Colorado), orthopets.com, 2026
- **url** : (page Prosthetics, orthopets.com)
- **archive** : `sources/PRD-016_orthopets-prosthetics_2026.html` (85 Ko) — consulté le 2026-09-16
- **chiffres** : Délai de fabrication : 15 jours ouvrés (lundi-jeudi) pour une prothèse, 9 jours
  pour une orthèse ; fabrication ne démarre qu'après paiement intégral (dispositif 100 % sur
  mesure, pas de stock). Frais de port supplémentaires : 55 USD (Alaska/Hawaii), ~60 USD
  (international, hors droits de douane éventuels) — **estimation de presse/page produit, pas un
  devis** [étiquette I4 ajoutée, `factcheck.md` E-FCK-013]. Exige une articulation fonctionnelle
  (coude ou genou/hanche selon le membre) chez l'animal pour contrôler la prothèse.
- **prix** : 2 125 USD — **prix catalogue lu, avec réserve explicite : prix générique schema.org
  d'une page de catégorie, pas un devis** [reformulé, `factcheck.md` E-FCK-013] — donnée
  structurée (`"@type":"Offer","price":"2125","priceCurrency":"USD"`) intégrée à la page elle-même
  (balisage SEO du produit générique « Prosthetics »), livraison gratuite déclarée.
- **applicabilité DASH-01** : `analogique` — confirme un ordre de grandeur de prix pour une
  prothèse animale sur mesure avec composant à restitution d'énergie, mais le prix affiché est
  un prix générique de référencement (schema.org), pas nécessairement le prix réel facturé pour
  un cas particulier — à recouper avec un devis réel si besoin.
- **confiance** : moyenne (prix structuré lu directement, mais nature « prix vitrine SEO »
  incertaine plutôt que tarif ferme)
- **détail** : Matériaux non détaillés dans le texte extrait (pas de mention carbone/composite
  explicite dans les passages lus) ; positionnement clinique fort (référence à des études de
  l'Université d'État du Colorado sur la biomécanique compensatoire des animaux à 3 pattes).
- **contredit** : —

---

### E-PRD-017 — Newsweek, article prothèses animales (2015) — ÉCHEC
- **quoi** : `publication`
- **origine** : Newsweek, "Prosthetic Legs for Dogs and Cats Go High-Tech", 2015-12-04
- **url** : https://www.newsweek.com/2015/12/04/prosthetic-legs-dogs-and-cats-go-high-tech-397603.html
- **archive** : `sources/PRD-017_newsweek-pet-prosthetics_2026.md` — tentative 2026-09-16, échec documenté
- **chiffres** : `NOT DOCUMENTED`
- **prix** : `NOT DOCUMENTED` — une estimation "~1500 USD" a été vue dans un résumé `WebSearch`
  mais **n'est pas retenue comme prix** ici (règle I4 : jamais un prix non lu personnellement).
- **applicabilité DASH-01** : nulle (échec, aucune donnée exploitable)
- **confiance** : basse
- **détail** : `curl` renvoie HTTP 406 (Not Acceptable), corps vide — blocage anti-bot probable
  exigeant des en-têtes supplémentaires. Pas de tentative `web.archive.org` dans cette vague.
  L'estimation de prix vue en résumé est reportée uniquement dans `OPEN_QUESTIONS.md` comme
  piste à vérifier, pas comme fait.
- **contredit** : —

---

### E-PRD-018 — Proteor Rush KID
- **quoi** : `produit`
- **origine** : Proteor (France/USA), us.proteor.com, page publiée 2021-07-29, modifiée 2021-08-04
- **url** : https://us.proteor.com/composants/rush-kid-amputated-foot-prosthesis/
- **archive** : `sources/PRD-018_proteor-rushkid_2026.html` (100 Ko) — consulté le 2026-09-16
- **chiffres** : Hauteur de montage basse : 51 mm (« Low build height »). Matériau : composite
  fibre de verre (« glass composite material »). **Aucun tableau masse/catégorie trouvé** — la
  section « Technical features » de la page est vide dans le HTML archivé (probable rendu
  JavaScript non capturé par `curl`, piège n°1 du brief confirmé sur cette page précise).
- **prix** : `NOT DOCUMENTED`
- **applicabilité DASH-01** : `analogique` — produit pédiatrique confirmé, hauteur de montage
  très basse (51 mm) potentiellement intéressante pour un intégration compacte, mais sans masse
  patient documentée ici impossible de conclure sur la couverture des 15 kg.
- **confiance** : basse pour les chiffres (tableau technique absent), haute pour l'existence du
  produit et son positionnement (« for children », terrain, jeu, escalade, course).
- **détail** : Livré avec coque de pied (« foot shell »). Fabricant : Proteor, mais le matériau
  « glass composite » et le style de gamme (« RUSH ») suggèrent une parenté ou un partenariat
  avec Ability Dynamics/RUSH Foot (E-PRD-012/E-PRD-013) — **à vérifier, piste ouverte** (aucune
  confirmation trouvée dans les sources lues que « Rush Kid » est fabriqué par Ability Dynamics
  plutôt que par Proteor lui-même).
- **contredit** : —

---

### E-PRD-019 — Freedom Innovations Defender (pied pédiatrique)
- **quoi** : `produit`
- **origine** : Freedom Innovations, catalogué par le distributeur SPS
- **url** : (voir E-PRD-002 pour la source catalogue)
- **archive** : `sources/PRD-002_spsco-pediatrics-catalog_2024.txt` (mêmes fichiers que E-PRD-002) — consulté le 2026-09-16
- **chiffres** : « User Weight Rating: 100 lbs » (≈45 kg) en tête de fiche, mais le **tableau de
  catégorie de raideur** publié juste après descend beaucoup plus bas : masse patient (lbs) —
  Cat 1P = 20–30, Cat 2P = 31–40, Cat 3P = 41–50, Cat 4P = 51–60, Cat 5P = 61–70, Cat 6P = 71–80,
  Cat 1A = 81–100. Converti : **Cat 1P = 9–14 kg**, Cat 2P = 14–18 kg, … Cat 1A = 37–45 kg.
  Fixation pyramide pédiatrique intégrée sans trous de boulon en avant-pied (brevet). Garantie
  18 mois, essai 60 jours. Référence : Defender Foot FS3-P ; coques FTC-1M-1 (16–18 cm) et
  FTC-2M-1 (19–21 cm).
- **prix** : `NOT DOCUMENTED` — catalogue B2B distributeur, pas de tarif affiché.
- **applicabilité DASH-01** : `à l'échelle près` — **la catégorie la plus basse trouvée dans
  toute cette campagne (9–14 kg) est juste en dessous des 15.1 kg du robot**, et la catégorie
  suivante (14–18 kg) l'encadre directement. C'est le résultat le plus fort de l'axe pédiatrique.
- **confiance** : haute (catalogue distributeur officiel, tableau lu intégralement, cohérence
  interne vérifiée : 7 catégories couvrant 9–45 kg sans trou ni chevauchement)
- **détail** : Pied à restitution d'énergie (« energy storage-return »), levier d'orteil
  allongé pour maximiser le stockage. Positionné comme le plus haut niveau de restitution
  d'énergie disponible en gamme pédiatrique selon le texte catalogue (revendication
  constructeur, non mesurée indépendamment ici).
- **contredit** : —

---

### E-PRD-020 — Össur Flex-Foot® Junior
- **quoi** : `produit`
- **origine** : Össur, catalogué par le distributeur SPS
- **url** : (voir E-PRD-002 pour la source catalogue)
- **archive** : `sources/PRD-002_spsco-pediatrics-catalog_2024.txt` — consulté le 2026-09-16
- **chiffres** : **Category Selection Chart** : Catégorie 1 = 15–24 kg (33–53 lbs), Catégorie 2 =
  25–34 kg (54–75 lbs), Catégorie 3 = 35–45 kg (76–99 lbs). Masse rated jusqu'à 100 lbs (45 kg).
  Hauteur de talon : ⅜ in. Hauteur de montage : 1 13/16 in (≈46 mm). Masse du pied : 10.2 oz
  (≈289 g). Garantie 8 mois. Pyramide mâle intégrée, profil bas.
- **prix** : `NOT DOCUMENTED`
- **applicabilité DASH-01** : `directe` sur le critère masse — **la Catégorie 1 (15–24 kg)
  démarre exactement à la masse du robot (15.1 kg)**. C'est la correspondance numérique la plus
  directe trouvée dans toute la campagne entre un produit du commerce et le robot DASH-01.
- **confiance** : haute (catalogue distributeur officiel, tableau lu intégralement)
- **détail** : Contrairement au nom, ce n'est pas explicitement une lame de sprint mais un
  « low profile energy storing foot » à usage général pédiatrique — la forme pyramidale du
  pied contribue à une raideur progressive à l'appui (revendication constructeur). Comparer
  avec E-PRD-025 (1E93 Ottobock, même tranche de masse, produit concurrent direct).
- **contredit** : —

---

### E-PRD-021 — Össur Flex-Run™ Junior (lame de sprint junior)
- **quoi** : `produit`
- **origine** : Össur, catalogué par le distributeur SPS
- **url** : (voir E-PRD-002 pour la source catalogue)
- **archive** : `sources/PRD-002_spsco-pediatrics-catalog_2024.txt` — consulté le 2026-09-16
- **chiffres** : Masse rated « up to 325 lbs (130 kg) » — **note de sanity check
  (`factcheck.md` E-FCK-015) : la source se contredit elle-même**, 325 lb = 147 kg et non 130 kg ;
  la table de sélection plafonne à 287 lb = 130 kg, donc le chiffre cohérent avec le reste du
  document est 287 lb, et « 325 » est probablement une coquille du catalogue pour « 287 ».
  Masse du pied : 11.9 oz (336 g).
  Hauteur de montage : 8¼ in (209 mm). Niveau d'impact : « High to Extreme ». Taille unique.
  Flex-Run Junior Category Selection Guide, en masse patient (lbs) : catégories 2 à 9 couvrant
  99–287 lbs (**≈45–130 kg** — donc pas de catégorie sous 45 kg documentée pour ce produit
  précis, contrairement au Flex-Foot Junior E-PRD-020).
  Adaptateurs pyramide mâle (75 g) ou femelle (100 g), M10.
- **prix** : `NOT DOCUMENTED`
- **applicabilité DASH-01** : nulle sur la plage documentée (catégorie la plus basse ≈45 kg,
  hors plage 15 kg) malgré le nom « Junior » — **la lame de sprint junior d'Össur ne couvre
  donc pas la tranche de masse la plus basse**, à l'inverse du pied de marche pédiatrique
  E-PRD-020. C'est une distinction importante pour la campagne : « pédiatrique » et « adapté à
  15 kg » ne se recouvrent pas systématiquement.
- **confiance** : haute pour le tableau (lu directement), mais **incohérence relevée** entre
  le nom du produit (« Junior ») et sa plage de masse réelle (jusqu'à 130 kg, catégorie basse à
  45 kg) — à signaler comme point d'attention, pas une erreur de lecture.
- **détail** : Décrit comme « the most flexible of running feet » de la gamme Össur, conçu pour
  transfémoral et transtibial à fort impact. Le terme « Junior » ici semble désigner davantage
  une distinction de gamme/style qu'une tranche d'âge stricte — à vérifier auprès d'Össur.
- **contredit** : —

---

### E-PRD-022 — Trulife Child's Play Foot
- **quoi** : `produit`
- **origine** : Trulife, catalogué par le distributeur SPS
- **url** : (voir E-PRD-002 pour la source catalogue)
- **archive** : `sources/PRD-002_spsco-pediatrics-catalog_2024.txt` — consulté le 2026-09-16
- **chiffres** : Méthode de sélection à 3 facteurs additifs (masse + niveau d'activité + longueur
  de moignon) donnant un « FactorSum » qui détermine le keel (D1 à D6). **Table I (masse)**
  démarre à 13–14 kg (facteur 0.8) et monte par paliers de 2 kg jusqu'à 29–30 kg (facteur 3.2),
  avec une deuxième colonne 31–65 kg (facteurs 3.8 à 6.2). Limite de masse globale du produit :
  65 kg (144 lbs). Tailles 13–21 cm. Keel en Delrin (résine acétal, pas composite carbone/verre).
- **prix** : `NOT DOCUMENTED`
- **applicabilité DASH-01** : `à l'échelle près` — **la table de sélection démarre à 13 kg**,
  sous les 15.1 kg du robot ; méthode de sélection intéressante en soi (approche multi-facteurs
  plutôt qu'un simple tableau masse↔catégorie) même si le matériau (Delrin) diffère des
  composites carbone/verre des autres entrées.
- **confiance** : haute (tableau complet lu, cohérence interne vérifiée sur les 3 tables)
- **détail** : « Appropriate for all lower limb pediatric amputees, including Symes ». Garantie
  24 mois sur le keel, 12 mois sur la coque cosmétique. Avertissement explicite du fabricant :
  choisir un keel plus souple que celui indiqué par la méthode annule la garantie.
- **contredit** : —

---

### E-PRD-023 — WillowWood P-POD™ / P-POD Impulse (pieds pédiatriques SACH/composite)
- **quoi** : `produit`
- **origine** : WillowWood, catalogué par le distributeur SPS
- **url** : (voir E-PRD-002 pour la source catalogue)
- **archive** : `sources/PRD-002_spsco-pediatrics-catalog_2024.txt` — consulté le 2026-09-16
- **chiffres** : Limite de masse : 132 lbs (60 kg) pour les deux variantes. P-POD Impulse utilise
  un composite « Pathfinder™ » avec talon Kevlar®. Sélection de raideur d'orteil (« Toe
  Stiffness ») par taille de pied et masse, en 3 niveaux (Low/Regular/High), ex. taille 13–14 cm :
  Low <20 lbs (<9 kg), Regular 20–35 lbs (9–16 kg), High >35 lbs (>16 kg) ; taille 21–22 cm :
  Low <60 lbs, Regular 60–90 lbs, High >90 lbs. Garantie 12 mois.
- **prix** : `NOT DOCUMENTED`
- **applicabilité DASH-01** : `analogique` — le P-POD standard est un pied SACH (Solid Ankle
  Cushion Heel, sans restitution d'énergie dynamique), donc moins pertinent structurellement ;
  le P-POD Impulse (composite Pathfinder/Kevlar) est plus proche d'une lame active et sa plus
  petite catégorie de raideur (9–16 kg pour taille 13–14 cm) encadre la masse du robot.
- **confiance** : haute (tableau lu intégralement)
- **détail** : Coloris disponibles Buff/Medium Brown/Tan. Inserts de talon (souple/médium/ferme)
  inclus pour tailles 15–22 cm, absents sous 15 cm. Fabricant basé en Ohio, USA.
- **contredit** : —

---

### E-PRD-024 — Fillauer AllPro Foot (catégorie la plus basse hors gamme pédiatrique dédiée)
- **quoi** : `produit`
- **origine** : Fillauer, catalogue technique « Lower Extremity » 2024
- **url** : (catalogue PDF constructeur)
- **archive** : `sources/PRD-003_fillauer-lower-extremity-catalog_2024.txt` — consulté le 2026-09-16
- **chiffres** : Pied K3/K4, coque fendue (split-toe), composite carbone. Masses de composant
  selon hauteur de montage : 420 g (15.2 cm) à 600 g (30.5 cm). **Catégorie la plus basse du
  tableau de sélection : 23–33 kg (50–74 lbs), référence 22-3A1/23-3A1/24-3A1** selon taille de
  pied (22/23/24 cm). Limite de masse haute : 150 kg (330 lbs). Durabilité conforme ISO 22675.
- **prix** : `NOT DOCUMENTED`
- **applicabilité DASH-01** : nulle (catégorie la plus basse à 23 kg reste au-dessus des
  15.1 kg du robot, contrairement aux entrées pédiatriques dédiées E-PRD-019/020/022/025).
- **confiance** : haute (tableau lu intégralement)
- **détail** : Le pyramide RPI permet deux positions d'alignement (30 % ou 35 % de la longueur
  du pied selon TF/TT). Pas un produit « pédiatrique » nommé mais sa catégorie basse touche la
  frange haute de l'enfance/adolescence.
- **contredit** : —

---

### E-PRD-025 — Fillauer Pediatric Formula™ (pylône ajustable en croissance)
- **quoi** : `produit`
- **origine** : Fillauer, catalogue technique « Lower Extremity » 2024
- **url** : (catalogue PDF constructeur)
- **archive** : `sources/PRD-003_fillauer-lower-extremity-catalog_2024.txt` — consulté le 2026-09-16
- **chiffres** : **Pylon Selection Table**, masse patient : 14–20 kg (30–45 lbs, réf. 178-120-5A),
  21–27 kg (46–60 lbs, -4A), 28–34 kg (61–75 lbs, -3A), 35–45 kg (76–99 lbs, -2A), 45–57 kg
  (100–125 lbs, -A). Limite de masse globale : 57 kg (125 lbs). **Hauteur de montage
  exceptionnellement basse : 3.8 cm (1.5 in)** pour toutes tailles de plaque de pied (16–24 cm).
  Masse du pied : 225–330 g. Version « Custom-Slotted Pylon » permet jusqu'à 2.5 cm de
  croissance verticale sans changer de composant. Compatible coque Össur sandal-toe standard.
- **prix** : `NOT DOCUMENTED`
- **applicabilité DASH-01** : `directe` — **la catégorie la plus basse (14–20 kg) encadre
  exactement les 15.1 kg du robot**, avec en plus la hauteur de montage la plus basse (38 mm)
  de toute cette campagne, un avantage potentiel pour l'intégration mécanique sur un robot compact.
- **confiance** : haute (tableau complet lu, cohérence vérifiée sur les 5 tranches)
- **détail** : Design à montage postérieur (« posterior mount ») optimisant flexibilité et
  puissance selon le catalogue. Pylône long en composite carbone. Accessoire : support de
  montage postérieur pédiatrique (réf. 180-10-3000), inclus avec le pylône Custom-Slotted.
- **contredit** : —

---

### E-PRD-026 — Ottobock 1E93 « Runner junior » — tableau de raideur complet (boutique US)
- **quoi** : `produit`
- **origine** : Ottobock, boutique professionnelle shop.ottobock.us, 2026
- **url** : https://shop.ottobock.us/Prosthetics/Lower-Limb-Prosthetics/Pediatric-Prosthetics/Pediatric-Feet/Runner-junior/p/1E93
- **archive** : `sources/PRD-021_ottobock-shop-1e93_2026.html` — consulté le 2026-09-21
- **chiffres** : **Stiffness chart 1E93 Runner junior**, en course longue distance : masse
  corporelle 15–20 kg → SPR-1, 20–25 kg → SPR-2, 25–30 kg → SPR-3, 30–37 kg → SPR-4,
  37–45 kg → SPR-5. Colonne « Sprint » explicitement marquée **« na »** pour toutes les
  tranches (pas de variante de raideur dédiée au sprint sur ce modèle junior, contrairement au
  1E90 Sprinter adulte E-PRD-001). Masse corporelle max : 99 lbs (45 kg). Masse du produit :
  6–7.4 oz (170–210 g). Hauteur système : 7.25 in (184 mm). Livré : lame carbone seule
  (adaptateur et semelle vendus séparément).
- **prix** : `NOT DOCUMENTED` — page affiche « $0.00 » et « MSRP $__ » (champs non remplis,
  prix conditionné à un compte professionnel connecté), aucun montant réel lu.
- **applicabilité DASH-01** : `directe` — **complète et confirme E-PRD-005/E-PRD-020/E-PRD-025** :
  la tranche 15–20 kg (SPR-1) démarre exactement à la masse du robot. **Reformulé,
  `factcheck.md` E-FCK-023** : trois chartes de sélection de trois fabricants distincts
  (Össur Flex-Foot Junior, Fillauer Pediatric Formula, Ottobock 1E93) segmentent commercialement
  la tranche 14–20 kg — c'est une **convergence de segmentation commerciale**, pas trois mesures
  indépendantes d'une même grandeur physique.
- **confiance** : haute (tableau lu directement sur le site officiel du fabricant, cohérent avec
  la nomenclature SPR déjà vue sur le 1E90 adulte E-PRD-001)
- **détail** : Positionnement de l'adaptateur réglable : antérieur pour course détendue/confort
  (plus de flèche), postérieur pour course puissante (plus de propulsion avant) — sans effet sur
  l'alignement de base selon le fabricant. Cette page confirme et complète E-PRD-005 (qui
  n'avait que le texte marketing sans le tableau).
- **contredit** : —

---

### E-PRD-027 — Ottobock WalkOn AFO (28U11) — orthèse à lame carbone
- **quoi** : `produit` (orthèse, pas une prothèse — lame d'AFO à restitution d'énergie)
- **origine** : Ottobock, boutique professionnelle shop.ottobock.us, 2026
- **url** : https://shop.ottobock.us/Orthotics/Custom-Orthotics/AFO---Ankle-Foot-Orthosis/Carbon-Fiber-AFO/WalkOn-AFOs/Walk-On-AFO/p/28U11~5K
- **archive** : `sources/PRD-022_ottobock-shop-walkon-afo_2026.html` — consulté le 2026-09-21
- **chiffres** : Tailles par pointure US (Small = US homme 5–6 / femme 6–8.5, hauteur 35 cm ;
  Medium = US homme 6–9 / femme 8.5–10, hauteur 36 cm ; tailles supplémentaires présentes mais
  non entièrement extraites). **Aucune limite de masse patient documentée** sur cette page —
  dimensionnement uniquement par pointure de chaussure, pas par masse corporelle.
- **prix** : `NOT DOCUMENTED` (« $0.00 » placeholder, compte professionnel requis)
- **applicabilité DASH-01** : `analogique` — exemple concret de lame élastique carbone en
  aval de la cheville *hors* contexte prothétique (orthèse pour pied tombant), structure
  potentiellement inspirante (lame fine, ancrée au mollet, ressort en flexion dorsale/plantaire
  passive), mais sans donnée de raideur/masse exploitable ici.
- **confiance** : moyenne (produit et dimensions confirmés ; absence de limite de masse est un
  résultat en soi, pas une lacune de lecture — la page ne semble simplement pas publier ce
  chiffre pour ce produit)
- **détail** : Indication : pied tombant avec spasticité légère au maximum (AVC, traumatisme
  crânien, sclérose en plaques, atrophie musculaire neurale, paralysie du nerf péronier).
  Rollover flexible au talon et à l'avant-pied. Calotte de mollet amovible.
- **contredit** : —

---

### E-PRD-028 — UCS Spirit — perches de saut à la perche (fibre de verre/carbone), gamme Kids
- **quoi** : `produit` (lame non prothétique — perche de saut à la perche, élément élastique
  le plus proche d'une « lame de sport » à grande déflexion du catalogue)
- **origine** : UCS Spirit (USA), ucsspirit.com, 2026
- **url** : https://ucsspirit.com/collections/spirit-poles-selector
- **archive** : `sources/PRD-023_ucsspirit-poles-selector_2026.html` (1.3 Mo) — consulté le 2026-09-21
- **chiffres** : Deux lignes identifiées directement sur la page : « UCS Spirit Vaulting Poles »
  (gamme générale, dimensionnée par masse et par numéro de flexion — le texte de la page
  indique que le dimensionnement se fait « by... » mais la suite du texte n'a pas été capturée
  dans l'extrait lu) et **« Spirit Poles - Kids »**, décrite comme conçue pour être « plus
  indulgente que les perches traditionnelles et durable pour les enfants », permettant de
  débuter le saut à la perche plus jeune. Relation flexion/masse (information générale de
  discipline, **non relue sur une page produit archivée**, confiance basse) : une perche plus
  raide (nombre de flexion bas, ex. 12.0) est utilisée par un sauteur plus lourd/performant,
  une perche plus souple (nombre de flexion haut, ex. 25.0) par un sauteur plus léger.
- **prix** : **266–1 241 USD** — **prix catalogue lu** directement sur la page archivée [fourchette
  corrigée depuis 266,00 USD seul, `factcheck.md` E-FCK-014 : « $266.00 – $1,241.00, depending on
  l[ength] » ; 266 USD est le prix de départ de la variante la plus courte (« Spirit Poles - Kids
  - 235 - 7'8" », SKU SPK-235), pas le prix de toute la gamme, qui monte jusqu'à 1 241 USD].
- **applicabilité DASH-01** : `analogique` — confirme qu'il existe un marché mature de lames
  élastiques longues (fibre de verre standard, carbone en option) explicitement dimensionnées
  par masse d'utilisateur, avec une gamme « enfant » distincte et documentée, dans un tout
  autre secteur (athlétisme) que la prothèse. La géométrie (perche longue et fine en flexion
  simple) diffère structurellement d'un pied de course, mais le principe de sélection par masse
  est directement transposable en méthode.
- **confiance** : moyenne (prix et existence de la gamme Kids lus directement ; le détail
  chiffré de la relation flexion↔masse provient d'un résumé de recherche, pas d'une page lue,
  et n'est donc pas repris comme un fait établi)
- **détail** : Fabriquées aux USA, conformes aux normes NFHS, USA Track & Field et World
  Athletics selon la page. La fibre de carbone/verre elle-même ne représente que 3–6 lbs
  (≈1.4–2.7 kg) de la masse totale de la perche selon une note de discipline générale relevée
  en recherche (non vérifiée sur une page archivée — à confirmer).
- **contredit** : —

---

## Notes de méthode pour cette vague

- Sources déjà archivées avant cette vague (`PRD-001` à `PRD-018`) : toutes dépouillées, aucune
  re-téléchargée. Deux échecs déjà documentés (`PRD-004`, `PRD-017`) confirmés tels quels.
- Nouvelles archives créées : `PRD-019` (oandpeast.com, page chargée mais sans contenu
  technique exploitable — pas d'entrée catalogue dédiée, juste un `.html` conservé),
  `PRD-020` (manualzz.com, bloqué par contrôle anti-bot — échec technique, fichier renommé
  `..._FAILED.html`), `PRD-021`, `PRD-022`, `PRD-023` (boutique Ottobock US et UCS Spirit,
  succès).
- Sept entrées supplémentaires (`E-PRD-019` à `E-PRD-025`) [décompte corrigé depuis « neuf »,
  `factcheck.md` E-FCK-022] ont été extraites de deux documents
  déjà archivés (`PRD-002`, `PRD-003`) qui contiennent chacun plusieurs produits distincts —
  conforme à la règle I1 (exhaustivité) du contrat : un document multi-produits ne doit pas
  masquer les produits qu'il contient derrière une seule entrée.
