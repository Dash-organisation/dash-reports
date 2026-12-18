> **Status (added 2026-12-18):** decision taken; no blade foot was designed or built. Still valid as the starting point if someone reopens the blade foot.
> **Date of the study:** 2026-09-14. **Language:** French.
> **Where things are now:** The code cited (`walk_mit/`, `leg2d/`, `training/`) is in [`nathmo/running_robot`](https://github.com/nathmo/running_robot/tree/f4d2cae/), at commit `f4d2cae`. The working files `FACTS.md`, `CONTRADICTIONS.md`, `OPEN_QUESTIONS.md`, `findings/` and `proto/` are not published, and the two theses are not either. The questions that are still open are in [`README.md`](README.md).

# DECISION.md — pied-lame DASH-01

**Écrite par l'orchestrateur, vague 4, le 2026-09-14.** Aucun agent n'écrit ici.
Campagne complète : vagues 0 à 3 exécutées, 5 agents, 82 claims, 19 sources archivées.

---

## 1. La recommandation, en une phrase

> **NE PAS engager le prochain semestre sur un pied-lame — non parce que l'idée est mauvaise,
> mais parce qu'elle n'est pas dimensionnable ni falsifiable dans l'état actuel du dossier —
> et dépenser d'abord 3 jours-homme de mesures à 0 CHF qui trancheront davantage que 203 h·GPU.**

**Degré de confiance : élevé sur le NO-GO tel que cadré, moyen sur la réorientation proposée.**

Élevé, parce que les trois piliers du NO-GO sont indépendants et qu'aucun ne repose sur une
source externe contestable : deux sont des lectures directes du dépôt que j'ai vérifiées
moi-même, le troisième est un constat d'absence. Moyen sur la réorientation, parce que le gain
du workspace (+0.6 à +1.25 m/s) est calculé sur le même modèle `leg2d` qui porte déjà ses
propres réserves, et que personne n'a instruit cette piste dans cette campagne.

---

## 2. Les trois chiffres qui la portent

| # | chiffre | ce qu'il établit | source | vérifié par moi |
|---|---|---|---|---|
| 1 | **14.27 N·m** contre **2.27 N·m** | Le « préload » que le plant oppose à zéro est un offset de **posture**, six fois plus grand que le préload physique — lequel n'est **pas modélisé du tout**. Le « 7.6× » qui motivait la campagne mesure autre chose que ce que j'ai écrit | `dash01.xml:175` qpos[11] = −0.201849 ; `build_model.py:150` springref = −0.7 ; `build_model.py:145-146` (préload non modélisé) ; `env.py:497` nomme lui-même « ~14 N·m » | **oui**, 28.65 × 0.498151 = 14.27 |
| 2 | **0.196 m**, pas 0.3115 m | Le Foot est à 51° nez en bas : le bras de levier d'une GRF verticale vaut 0.3115·cos 51°. Toute conversion k_lin↔k_ang du dossier est affectée d'un facteur **2.53** (en r²). La fourchette cible 150–1000 N·m/rad est **dominée par ce choix de r** (facteur ~4) et non par la loi d'échelle (facteur 1.57) | `make_foot_variants.py:32` ; C-RED-001 | **oui**, et contrôle indépendant : 0.3865·sin 51° = 0.300 m retrouve le « ~28 cm » de `FACTS.md` §3 par une autre voie |
| 3 | **−0.10 à −0.20 m/s certains** contre **+0.6 à +1.25 m/s** | Le coût de la lame est chiffrable et négatif ; son gain est `NOT DOCUMENTED`. Récupérer la moitié du « fold territory » perdu au snap-through vaut dix fois plus, et c'est le **rang 1** de la thèse | `FACTS.md` §7 (0.93 m/s/kg, non dérivé) ; §9 (fold territory 0.42 m) ; §16 (classement) ; C-RED-013 | **oui**, contrôle du modèle v = 2·X·f : 2 × 1.10 × 3.4 = 7.48 ≈ 7.4 m/s de `FACTS.md` §8 |

---

## 3. Ce que le red team a démoli, et ce qu'il n'a pas réussi à démolir

### Démoli

1. **Le problème du préload — donc Q-009, donc le protocole de 203 h·GPU bâti pour y répondre.**
   Close par dissolution. L'équivalent-lame d'un offset de moment est un **précintrage de 1.09°
   (k = 750) à 2.34° (k = 350)**, soit 6–13 mm de décalage de pointe : c'est la définition d'une
   lame en J ou en C, pas un obstacle. Voir `CONTRADICTIONS.md` C-ORCH-009.
2. **La « convergence de trois voies indépendantes ».** C'est une **chaîne** : `robotics` a écrit
   en premier, `biomech` l'a lu, `sim` a lu les deux. Et ATRIAS est hors sujet — ressort en série
   **proximale** dans son propre 4-barres, pas un porte-à-faux distal. Seul Beck 2016 est un
   témoin réel. La conclusion (adoucissement) reste juste ; la confiance était surévaluée.
   **C'est ma faute de conception** : j'ai passé les résultats de chaque agent aux suivants dans
   les prompts de lancement, ce qui a fabriqué la corrélation que j'ai ensuite prise pour une
   confirmation.
3. **Le verdict matériau conditionnel.** Erreur arithmétique dans `C-MAT-005` : le seuil de
   bascule « verre → carbone si masse > 120–150 g » est placé 1.6–2× au-dessus de la valeur
   qu'il arbitre, donc **il ne peut jamais se déclencher**. C'était un verdict à plat habillé en
   verdict conditionnel.

### Résisté

1. **La dérivation de poutre de C-SIM-006** — la migration du contact est un adoucissement net
   (moment ∝ L, enfoncement ∝ L³, k ∝ 1/L). Vérifiée deux fois. Réserve non tranchée : k = 2EI/L
   ou 3EI/L selon qu'on égale la pente de pointe ou la corde, facteur 1.5.
2. **`C-SIM-010`** — dix termes de reward liés au contact lisent un geom unique par pied et
   **ne lèveraient aucune erreur** sur une lame : ils rendraient une courbe plausible et fausse.
   C'est le meilleur travail du dossier et il reste valable quelle que soit la décision.
3. **La BOM prix/délais.** Provenance des prix tenue, aucun devis inventé, trois voies sur
   quatre écartées avec leur chiffre.
4. **La lame comme atténuateur d'impact** — mais ce n'est pas un projet de vitesse, et il faut
   alors le dire et le cadrer autrement.

---

## 4. Ma position personnelle, là où elle diffère du red team

Je retiens le `NO-GO`, mais **je refuse un de ses arguments**. Le red team juge partiellement la
lame sur les m/s (C-RED-013), or la thèse l'a explicitement placée **hors du classement vitesse**
(`FACTS.md` §16) : la juger au mètre par seconde est une erreur de catégorie, que le red team
commet dans sa section coût d'opportunité tout en la reconnaissant ailleurs.

L'argument qui emporte vraiment la décision n'est donc **ni** l'arithmétique **ni** le coût
d'opportunité. C'est **C-RED-011, et il ne dépend d'aucun calcul** : les trois bénéfices
revendiqués de la lame — moment de contact, CoP mobile, restitution élastique distale — sont
**tous des phénomènes de contact**. Or μ, `solref` et `solimp` ne sont **pas mesurés**
(`FACTS.md` §3 : le μ = 1.0 du modèle est une convention, et l'adhérence réelle est décrite comme
« faible » sans chiffre), et **le robot n'a jamais touché le sol**. On ne peut donc ni les
simuler crédiblement, ni les mesurer sur le matériel. **Un projet dont le livrable central n'est
falsifiable par aucun moyen disponible ce semestre n'est pas un projet de recherche, c'est un
pari.**

---

## 5. Les expériences, dans l'ordre, avec leurs critères pass/fail définis AVANT exécution

### Étape 1 — le paquet de déblocage : 3 jours-homme, 0 CHF, 0 GPU·h

À faire **avant toute dépense**, et qui tranche davantage que 203 h·GPU.

| jour | action | critère pass/fail, posé maintenant | débloque |
|---|---|---|---|
| 1 matin | **Mesurer μ** au plan incliné, 3 surfaces | **μ ≥ 0.7** → pass. μ < 0.7 → le moment de contact n'est pas exploitable, le NO-GO se durcit définitivement | R2 |
| 1 aprem | Lancer `proto/grf_cop_probe.py` (non publié) sur `imp_m3_long` | écart-type relatif de r·sin β **< 0.25** sur la fenêtre F ≥ 0.5·F_pic → pass | R1 |
| 2 matin | **Benchmark de coût de contact** (diff 5, ~25 lignes, 1 min) | surcoût de `mj_step` **< ×1.5** → pass | R5 |
| 2 aprem | Mesurer **r** et l'assiette réelle du Foot sur l'ancienne CAO ([`legacy-cad`](https://github.com/Dash-organisation/dash-cad/blob/main/archive/legacy-cad/README.md)) | ferme C-RED-001 et C-ORCH-001 par la mesure au lieu de la trigonométrie | — |
| 3 | Calculer la **charge de chute**, refaire le dimensionnement à EI = 8–100 N·m² | dit si le budget de 40 g est tenable **du tout** | R3 |

**Règle d'arrêt, posée avant de commencer : si R1 ou R2 échoue, le NO-GO est définitif et la
campagne s'arrête là.** Ni budget cluster ni budget matière n'y changeraient quoi que ce soit :
une lame dont on ne sait pas dimensionner la raideur, ou dont le pied glisse, n'est pas
dimensionnable.

### Étape 2 — seulement si R1 **et** R2 passent

Un bras **précintré** (`ankle_preload` préservé, k ∈ [350, 750]), **n ≥ 5 seeds**, endpoint
pré-enregistré = **distance parcourue en greedy**, pas la survie. Il doit battre `rigid` sur une
métrique de **vitesse**. C'est la seule expérience qui puisse faire bouger C-ORCH-006.
**Ne PAS lancer le protocole de 203 h·GPU de C-SIM-019 tel quel** : bien construit, cible
inexistante depuis C-RED-002.

### Étape 3 — banc, puis robot

Sans objet tant que l'étape 1 n'est pas passée.

---

## 6. Budget et délai de l'option retenue

| | montant | délai |
|---|---|---|
| **option retenue (étape 1)** | **0 CHF**, 0 GPU·h | **3 jours-homme** |
| option écartée (lame, voie plaque de catalogue) | < 500 CHF, matière + découpe | 1–2 semaines |
| option écartée (protocole Q-009) | 203 h·GPU, ~96 soumissions | 1–2.5 jours de cluster |

Les 500 CHF **ne sont pas engagés** et le délai « commander avant fin septembre » **n'a pas
besoin d'être tenu**, puisque rien n'est commandé.

---

## 7. À mesurer ou à demander avant toute dépense

| # | quoi | à qui / comment | pourquoi c'est bloquant |
|---|---|---|---|
| 1 | **μ du pied**, mesuré | plan incliné, une après-midi | paramètre dominant de toute la thèse lame (R2) |
| 2 | assiette réelle du Foot sous charge, et **r ≈ 65 mm** | ancienne CAO ([`legacy-cad`](https://github.com/Dash-organisation/dash-cad/blob/main/archive/legacy-cad/README.md)) | ferme C-RED-001 et C-ORCH-001 par la mesure |
| 3 | `memory/hardware-speed-ceiling.md` | **N. Morand** | seule source du « 9× » et du « 0.93 m/s/kg », les deux non dérivés (C-ORCH-005) |
| 4 | dimensions et référence du **tube carbone** de 40 g | **N. Morand** | c'est la pièce que la lame remplace, et la baseline de masse (Q-002) |
| 5 | capteurs d'impact au pied : installés ou seulement envisagés ? | inspection + **M. Aebi** | C-ORCH-002, détermine si l'observabilité part de zéro (Q-005) |
| 6 | modalités d'accès et coût du **LPAC/MAKE** hors cours | coach identifié (fiche non publiée) | Q-014, conditionne la voie (b) si le projet reprend |

---

## 8. Ce qui doit être mis à jour dans le dépôt — à proposer, jamais à appliquer soi-même

[`running_robot`](https://github.com/nathmo/running_robot/tree/f4d2cae/) est en lecture seule pour cette étude. Les points ci-dessous sont à
**transmettre à N. Morand**, pas à patcher.

| fichier | ce qui devrait changer |
|---|---|
| `walk_mit/env.py:497` et `:522-524` | le commentaire dit juste (« ~14 N·m of stance preload ») mais le nom `ankle_preload` induit en erreur : ce n'est pas le préload du ressort. Renommer, ou documenter l'écart avec les 2.27 N·m physiques |
| `walk_mit/model/build_model.py:145-146` | le TODO « préload non modélisé » est exact et **central** — il mériterait d'être remonté en tête de fichier, c'est lui qui a fait dérailler cette campagne |
| `walk_mit/config.py:397`, `:1740`, `:2357` | le « 9× » et le « 0.93 m/s/kg » renvoient à un fichier absent du dépôt. Soit restaurer `memory/hardware-speed-ceiling.md`, soit marquer les deux comme non dérivés |
| `walk_mit/model/make_foot_variants.py:27-30` | le constat « fatal for a foot whose whole point is its footprint » est un résultat de premier plan enterré dans un docstring (C-RED-015) |
| `walk_mit/domain_rand.py:154` | un seul scalaire tiré pour les deux côtés : le plant ne peut pas exprimer l'asymétrie gauche/droite que `make_foot_variants` documente pourtant |

---

## 9. Ce que cette campagne a produit de réutilisable, quelle que soit la décision

Une décision négative n'annule pas le travail. Restent acquis et indépendants de la lame :

1. **C-ORCH-001 / Q-004 résolues** — le « real spec » 28.65 N·m/rad du code **est** le ressort
   d'Aebi à un bras de levier r ≈ 65 mm (concordance à 0.73 % sur deux quantités indépendantes).
2. **La raideur mesurée du vrai ressort, 41.4 N·m/rad**, qui n'était pas au dossier.
3. **C-SIM-010** — les dix termes de reward de contact qui ne lèveraient aucune erreur sur une
   géométrie de pied non ponctuelle. Ce piège vaut pour **toute** future étude de pied.
4. **C-SIM-008** — une modification **passive non instrumentée** ne casse ni les dimensions
   d'obs/action ni les checkpoints ; c'est **ajouter un capteur** qui les orpheline.
5. **Le protocole statistique de C-SIM-019** — n = 6, endpoint binaire, seuils posés d'avance.
   Sa cible est morte, sa méthode corrige l'échec documenté d'août 2026 et se réemploie telle
   quelle.
6. **La démonstration qu'une erreur dans `FACTS.md` se propage à tous les agents sans qu'aucun
   ne puisse la contredire**, puisqu'aucun n'a d'autre source sur le robot. Les quatre ont repris
   mon erreur sur le préload. Seule la vague 3, mandatée pour attaquer, l'a vue.

---

## 10. La réorientation proposée, et son statut

**Le workspace est le rang 1 de la thèse, vaut +0.6 à +1.25 m/s, et personne ne l'a instruit** —
ni la thèse au-delà de la recommandation, ni cette campagne. L'anisotropie (rang 2) vaut
+0.65 m/s de moyenne sur 100 m.

**Statut honnête de cette proposition : elle n'a PAS été instruite ici.** Elle sort d'un seul
calcul du red team sur le modèle `leg2d`, que j'ai vérifié mais qui porte les réserves propres à
ce modèle. Je la recommande comme **prochaine campagne**, pas comme conclusion établie. La
traiter autrement reproduirait exactement l'erreur de cette campagne-ci : partir d'une hypothèse
qu'on n'a pas encore attaquée.
