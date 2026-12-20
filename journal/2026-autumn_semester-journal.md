> **Status (added 2026-12-18):** aligned with the semester report on 2026-12-18. The report is the reference for the results.
> **Date of the study:** written on 2026-12-11, week S14 and the next steps added on 2026-12-18. **Language:** French.
> **Where things are now:** code in [`dash-sim2real`](https://github.com/Dash-organisation/dash-sim2real), CAD in [`dash-cad`](https://github.com/Dash-organisation/dash-cad), design studies in [`research/`](../research/README.md). The weekly notes (Notion), the presentations and the report are not published.

# DASH-01 — Journal du semestre (automne 2026)

Dec 11, 2026 · @TK

## Vue d'ensemble

En 14 semaines, l'objectif est passé de « courir vite » à « tenir debout avec une politique RL sur le vrai robot ». Le 09/12, STAND-08 tient **20 s debout sans être touché, harnais détendu** (run S8). La même politique a été lancée huit fois pour 20 s ce jour-là, et le critère du rapport est atteint dans trois essais : S8, S11 et S12. La garde de rythme a arrêté S11 et S12 après 13 s, alors que le robot était stable. Avec les trois runs perturbés du 16/12, le robot est resté debout plus de 10 s dans six des 11 essais de STAND-08 présentés dans le rapport. Les deux limites restantes sont matérielles : Raspberry Pi 3B trop lent (91–95 Hz au lieu de 100) et cames qui bougent.

Les quatre objectifs successifs :

1. **Courir plus vite** (S1–S2) — abandonné : modes de défaut cinématiques, pas de robot qui marche.
2. **Faire tenir la V1 debout** pour la thèse de Nathann (S2–S3) — réussi avec un pied plat en TPU.
3. **Marcher pour le Swiss Robotics Day** (S4–S7) — redesign V2 non validé en simulation ; la V2 ne tient pas debout (28/10).
4. **Tenir debout en V2 (xshape), puis avec une politique** (S7 → aujourd'hui) — debout passif (11/11), debout en MIT (30/11), politique 20 s (09/12).

*Chart: Quatre objectifs successifs ; STAND-08 tient 20 s le 9 décembre (objectifs et jalons du semestre · 7 sept → 11 déc)*

Chaque objectif est né de l'échec ou du succès du précédent ; depuis le midterm, tous les jalons portent sur la tenue debout.

**Qui fait quoi :** Tim — mécanique, jumeau numérique, déploiement et sim-to-real hardware. Léo-Paul — entraînement RL (séries STOP, GAIT, STAND, QUIET). Nathann — passation, derniers commits jusqu'au 30/09.

**Statuts utilisés :** *conçu* (papier / CAD), *construit* (pièce ou code existant), *testé* (essayé sur robot, banc ou simu, avec un résultat), *écarté*, *décidé*, *doc*.

## S1–S2 · 7–20 septembre — Reprise du projet et NO-GO sur la lame

Prise en main de DASH-01 avec Nathann, premier pied plat, et une campagne de recherche qui conclut à ne pas engager le semestre sur un pied-lame.

- **Familiarisation** (doc) — lecture des thèses Morand et Aebi, du repo `running_robot` et du jargon RL ; prise en main du robot avec Nathann. Création de la base de connaissance du Project Claude.
- **Objectif 1 : courir plus vite** (écarté plus tard) — plafond théorique \~6 m/s (Morand §3.6) contre 0.23 m/s mesurés sur le rig leg2d.
- **Pied V1 plat en TPU** (testé) — premier pied plat pour tenir debout à l'arrêt, TPU pour amortir les chocs, cheville verrouillée.
- **Équipe d'agents de recherche** (doc, 14/09) — repo local `Recherches` (non publié) : orchestrateur + 5 sous-agents, contrats, red team.
- **Pied-lame : campagne de décision → NO-GO** (écarté, 14/09) — 82 claims, 19 sources. Gain non dimensionnable sans mesures de contact (μ, solref, solimp) ; coût certain de −0.10 à −0.20 m/s. Paquet de mesures à 0 CHF proposé.
- **Pied-lame : état de l'art lancé** (16/09) — vague 0 de la campagne SOTA.

**Héritage de Nathann cette semaine-là :** pipeline Walker v2 sur GPU (MJX/JAX, Izar), meilleure politique en simulation 101.9 m à 3.04 m/s sur base libre ; travaux sur l'arrêt (« brake search »). Simulation uniquement.

Sources : Rapport hebdo (« 2 premières semaines », Notion, non publié) ; [`research/blade-foot/DECISION.md`](../research/blade-foot/DECISION.md) ; git `Recherches` (non publié) et `DASH-01_leo`.

## S3 · 21–27 septembre — État de l'art lame, genou à courroie, V1 debout

La V1 tient debout grâce au pied plat (objectif 2 atteint) ; la lame et la courroie sont étudiées sur papier puis repoussées.

- **Pied-lame : état de l'art** (doc, 21–22/09) — 117 entrées (produits, paralympique, robots, modélisation, fabrication) ; 26 corrections de fact-check, dont la conversion kN/m → N·m/rad ; `REPORT.md` + `ANNEX_DASH01.md` + page HTML (non publiée).
- **Réflexion lames** (22/09) — « un projet de semestre à lui seul », grandes déformations très non linéaires. Constat : il faut une flexion de cheville pour que le pied touche le sol à plat.
- **Genou à courroie : faisabilité** (écarté, 25/09) — Gates 8MGT-21, 40 dents, 1:1 (64 % de la capacité au pic de 144.5 N·m) ; précharge 1.5–3 kN ; motivé par le ratio 4-bar très variable (0.27–8.4). Faisable sous conditions, reporté.
- **Brainstorm transmissions** (22–29/09) — courroie / câble / pushrod, pied d'autruche à tendons.
- **Objectif 2 réussi** (testé, fin S3) — la V1 à pied plat tient debout.

Sources : Rapport hebdo (22.09) ; [`research/blade-foot/sota/REPORT.md`](../research/blade-foot/sota/REPORT.md) ; [`research/knee-belt/REPORT.md`](../research/knee-belt/REPORT.md) ; Notion Brainstorm.

## S4 · 28 septembre–4 octobre — Cap sur la marche pour le Robotics Day

Le succès de la V1 debout relance l'idée de marcher ; on garde la structure actuelle et on vise une version qui fonctionne pour le Swiss Robotics Day (13/11).

- **Décision de structure** (décidé, 29/09) — courroie « dans un deuxième temps », pas d'optimisation ce semestre, lame éventuellement en fin de semestre. Réflexions sur workspace, pose d'init et stabilité.
- **Objectif 3 : marcher** (lancé) — démo visée au Robotics Day.
- **Impressions 3D** — environ 0.6 kg imprimés (108 + 300 + 200 g).
- **Arrivée de Léo-Paul (RL)** — documentation de la continuation (29/09), fusion du `main` de Nathann et rejeu des politiques (02/10) ; début des séries STOP.
- **Fin de la passation de Nathann** (30/09) — nettoyage du code obsolète.

Sources : Rapport hebdo (29.09) ; Notion Log Impressions (sem 4) ; git `DASH-01_leo`.

## S5 · 5–11 octobre — Redesign V2

Première version du redesign V2 : workspace agrandi, pied plus grand, robot plus robuste. Rien n'est encore validé en simulation.

- **Hanches rapprochées** (conçu) — distance entre les deux moteurs réduite pour agrandir le workspace.
- **Tiges croisées** (conçu) — garder le pied parallèle au sol, censé faciliter l'apprentissage de la marche.
- **Protections** (conçu) — support moteur avec coussin TPU qui freine le moteur en cas de chute ; câbles passés vers le haut.
- **Pied TPU V2** (conçu) — recycle l'ancien pied, plus grande surface au sol.
- **Bielle** (calcul) — analyse du flambage sous le poids du robot, intérêt d'un sandwich carbone.
- **Tibia collé** (construit) — nettement meilleure résistance à la torsion.
- **Impressions 3D** — 210 g (sem 5).
- **Note pour le rapport** — parler de ZMP et de CoM.

Sources : Rapport hebdo (05.10) ; Notion « Améliorations du design méca » ; Log Impressions (sem 5).

## S6 · 12–18 octobre — V2 finalisée, commandes, premier export MuJoCo

Le design V2 est terminé et part en production ; le premier export Fusion → MuJoCo révèle des problèmes d'angles et de masses.

- **Design V2 fini** (construit) — plaques carbone commandées chez Waterjet.ch, premières plaques alu, genou redessiné, protège-genou, petits tubes dans les bumpers de pied. Lancement des impressions.
- **Exploration Motiongen** (étude) — longueurs de pushrod et d'Achille pour un grand mouvement avec le pied à plat le plus longtemps possible.
- **Export Fusion 360 → MJCF** (en cours) — garder les boucles ouvertes (genou, talon) pour un robot sériel, puis les refermer en Python ; poser le robot dans la bonne pose avant de définir les angles initiaux et les bornes.
- **Masses et inerties** (testé) — CAD 13.59 kg contre 15.14 kg pesés ; allocation de +1 kg dans le modèle (14.54 kg dans le xshape).
- **État de la situation** (doc, 18/10) — objectifs, conçu / construit / testé, risques (goupilles, kill switch, inconnu sim-to-real). Robot pas encore assemblé.
- **Léo-Paul** — STOP-01 à 06 (meilleur : STOP-03 par imitation, 21/32) ; branche v2 et plan d'entraînement pour le Robotics Day ; GAIT-01 à 11 sur le plant CAD-v2.

Sources : Rapport hebdo (13.10) ; dossiers de commande carbone et alu (non publiés) ; Notion Inerties ; Notion « État de la situation (18 octobre 2026) » ; [`docs/rl/EXPERIMENTS.md`](https://github.com/Dash-organisation/dash-sim2real/blob/main/docs/rl/EXPERIMENTS.md).

## Vacances · 19–25 octobre — Impression des pièces V2

Semaine calme côté documentation : les traces sont surtout des impressions terminées.

- **Production** — G-codes passés dans `Dash_2print/gcodes/done`, pièces V2 imprimées.
- **Léo-Paul** — expériences de marche sur le plant CAD-v2 (23/10), puis CLEARANCE (27/10) : 0.10–0.35 m/s en simulation.

Sources : dates des fichiers d'impression (`Dash_2print/`, non publié) ; git `DASH-01_leo` ; [`docs/rl/EXPERIMENTS.md`](https://github.com/Dash-organisation/dash-sim2real/blob/main/docs/rl/EXPERIMENTS.md).

## S7 · 26 octobre–1er novembre — Échec de la V2, xshape, midterm

La V2 ne tient pas debout ; le xshape est conçu en deux jours, et le midterm du 29/10 force un recentrage sur la méthode.

- **Poses et calibration** (testé, 27–28/10) — Home sur la pose debout v36 (semelles à plat, CoM au-dessus), jumeau web sur la pose homing v7, zéro « init (à genoux) » distinct de Home ; maintien MIT avec raideur et amortissement par rôle d'articulation.
- **IMU** (construit, 27/10) — Sense HAT déplacé sur le toit, gravité sur +Z de la puce.
- **Premier test V2 : ne tient pas debout** (testé, 28/10) — la tige d'Achille croisée travaille en traction au talon ; avec les pièces imprimées et le jeu, la chaîne ne tient pas.
- **Redesign xshape** (construit, 28/10 → 04/11) — Achille déplacé à l'avant du pied et ancré au-dessus du genou ; étude des forces sur trois versions (triangle, V2, xshape) ; couplage cheville/genou |0.78| au lieu de |1.72|. Validé, part en production.
- **Midterm** (29/10) — 21 + 19 slides (méca Tim, RL Léo-Paul). Critiques du prof : pas de méthodologie, « pourquoi un nouveau pied alors que la V1 tient ? », pas de simulation avant le redesign.
- **Retour sur le midterm** (doc) — trop d'objectifs en 7 semaines ; décision : baby steps, démarche académique, suivi hebdomadaire demandé.
- **Recherche : robots à tibia croisé** (doc, 30/10) — justification de l'architecture xshape.

Sources : Rapport hebdo (28.10) ; présentation midterm V2 (non publiée) ; Notion « Retour Présentation Midterm » ; git `DASH-01` (27–28/10) ; [`CHANGELOG.md` de `dash-cad`](https://github.com/Dash-organisation/dash-cad/blob/main/CHANGELOG.md).

## S8 · 2–8 novembre — Recentrage et jumeau à boucles fermées

Réponse au midterm : une méthode, un seul objectif (tenir debout en V2), et une simulation qui précède le matériel.

- **Deck « où on en est »** (décidé, 02/11) — option conservatrice (pied V1 validé par petits pas) contre option risquée (redesign) ; planning S8–S14 avec rapport en S12–S13. Choix : xshape, redesign ciblé de l'Achille.
- **Objectif 4 : tenir debout en V2, puis avec une politique** (en cours) — la marche passe après.
- **Cartes de force V1 / V2 / Achille** (testé, 02–03/11) — calage sur la Fig. 3.12 de Morand (19.4:1 retrouvé). Workspace V2 : −47 % d'aire au pied, cond(J) 14.7 contre 4.2.
- **Pipeline Fusion → MJCF à boucles fermées** (testé, 04/11) — export ACDC4Robot (arbre, 14 joints) puis `close_loops.py` : 4 contraintes `connect` (genou + Achille), 6 DDL. Modèle xshape v8.
- **SCITAS (Izar)** (doc, 06/11) — accès aux GPU pour l'entraînement.

Sources : présentation « explications » (non publiée) ; [`research/achilles-xshape/`](../research/achilles-xshape/README.md) ; [`pipeline/README.md` de `dash-cad`](https://github.com/Dash-organisation/dash-cad/blob/main/pipeline/README.md) ; [`docs/scitas/README.md`](https://github.com/Dash-organisation/dash-sim2real/blob/main/docs/scitas/README.md).

## S9 · 9–15 novembre — Le xshape tient debout seul, première politique

Le robot xshape tient debout passivement le 11/11 ; le premier essai de politique échoue parce que la pose d'init du robot n'est pas celle du RL.

- **Pose homing v8** (testé, 09/11) — Home et jumeau sur l'export v8, semelles à plat sur la nouvelle Achille.
- **Init moteurs et alignement IMU** (10/11) — préparation du premier déploiement.
- **Robot debout sans contrôleur** (testé, 11/11) — grâce aux pieds en X : premier critère « debout » atteint en V2.
- **Première politique sur le robot** (testé, 11/11) — `standing04_xshape_best` ; le robot cherche sa pose de départ pendant plus d'1 s avant que la politique démarre. Pas concluant. IMU mise à jour.
- **Swiss Robotics Day** (13/11) — démo visée : robot debout stable sur la corde. Résultat de la démo : non documenté.
- **Léo-Paul** — STAND-03/04 sur trois plants (V1, V2, X) ; X : 72/80.

Sources : Rapport hebdo (11.11) ; git `DASH-01` (09/11) ; logs du premier run (non publiés) ; [`docs/rl/EXPERIMENTS.md`](https://github.com/Dash-organisation/dash-sim2real/blob/main/docs/rl/EXPERIMENTS.md).

## S10 · 16–22 novembre — Runs 1 à 9 et la chasse aux 100 Hz

La politique redresse le torse sur le vrai robot, mais la boucle ne tient que 60–76 Hz ; deux plans de performance et un lancement depuis le terminal ramènent 100 Hz le 20/11.

- **Stabilité statique du xshape** (testé, 16/11) — CoM dans le polygone (marge 9.9 cm vers l'arrière) ; hessienne gravitaire : kp\_crit ≈ 305 N·m/rad (329 N·m/rad sur le modèle final `xshape-standing-f8`, la valeur du rapport et du [`pipeline/README.md` de `dash-cad`](https://github.com/Dash-organisation/dash-cad/blob/main/pipeline/README.md)). Conséquence : un PD à kp 40 ne peut pas tenir le robot.
- **Calibration xshape et handover SET\_POS → politique** (testé, 16/11) — offsets dérivés de la pose debout, garde-fous d'armement, handover aux gains d'entraînement.
- **Graphify sur le code** (doc, 16/11) — graphe de 6172 nœuds pour naviguer le repo.
- **Runs 1–4** (testé, 17/11) — `deploy_to_pi.sh`, zéro pris debout, trois bugs d'entrée corrigés (gyro en °/s, IMU retournée de 180°, signe du couple), garde de workspace. La politique redresse le torse (−7° → 0°), tient \~1.6 s, mais la boucle tourne à 60 puis 76 Hz.
- **Plan B : inférence dans un processus séparé** (testé, 18/11) — `policy_worker.py`, équivalence bit à bit ; aucun gain sur le Pi (\~1.5 ms d'aller-retour). Gardé actif par choix.
- **Plan C : socket CAN brute** (testé, 20/11) — python-can coûte \~88 µs par trame contre \~8 µs en AF\_CAN brut ; CPU de la boucle CAN 33 → 17 %. IMU 120 Hz essayée puis remise à 200 Hz.
- **Runs 5–9 et `policy_cli`** (testé, 20/11) — run 5 à 83 Hz, runs 6–8 (web UI) à 88 Hz, **run 9 (terminal) à 100.0 Hz**. Mais la politique laisse le robot partir en avant (+0.1 → +14.1°) : rejeu hors ligne, robot hors du domaine d'entraînement.
- **Sifflement des moteurs** (constaté, 20/11) — ondulation de courant des cames 4–6 A rms en MIT contre \~0 en SET\_POS.
- **Léo-Paul** — QUIET-01 v1/v2 (22–23/11) : retour et maintien de la posture ; X : 89/96.

Sources : Rapport hebdo (16.11, 20.11) ; [journal du 17/11](https://github.com/Dash-organisation/dash-sim2real/blob/main/docs/sim2real/journal/2026-11-17_journal.md) ; [journal du 20/11](https://github.com/Dash-organisation/dash-sim2real/blob/main/docs/sim2real/journal/2026-11-20_journal.md) ; [analyse du plan C](https://github.com/Dash-organisation/dash-sim2real/blob/main/docs/sim2real/analysis/2026-11-20_analysis_plan-c-raw-can.md) ; [`docs/sim2real/logs/`](https://github.com/Dash-organisation/dash-sim2real/tree/main/docs/sim2real/logs).

## S11 · 23–29 novembre — Nouveaux repos et diagnostic du sifflement

Le code passe dans l'organisation Dash, et le sifflement est localisé : il vient du mode MIT des drives, pas de la mécanique de la jambe.

- **Migration vers l'organisation Dash** (doc, 23–24/11) — `dash-sim2real` (contrôleur, BalanceRL, checkpoints, journaux), `dash-reports` (logs bruts, galeries), `dash-cad` (export Fusion complet, pipeline, `TIPS.md` pour le prochain designer). Historique neuf, une seule branche d'entraînement, PR et hooks.
- **Guides** (doc, 24/11) — SCITAS (SSH, venv, Slurm), batterie 13S (drives 18–52 V, pack à garder à 50–51 V), procédure CubeMars.
- **Test Kd** (testé, 24/11) — bundles à consigne figée, kd 0.5 à 5 : tous sifflent ; oscillation auto-entretenue que seul LIMP arrête. Règle : **pas de MIT sous charge** tant que ce n'est pas corrigé.
- **Banc came libre `mit_bench`** (testé, 25/11) — AKE90-8 détaché : mêmes raies acoustiques ; continue à kp = kd = 0, s'arrête avec SET\_CURRENT 0. La mécanique n'est pas la cause.
- **Plan banc boucle de courant** (doc, 26/11) — préparation des essais du 30/11.

Sources : [`HISTORY.md`](https://github.com/Dash-organisation/dash-sim2real/blob/main/HISTORY.md) ; [`README.md` de `dash-cad`](https://github.com/Dash-organisation/dash-cad/blob/main/README.md) ; [journal du 24/11](https://github.com/Dash-organisation/dash-sim2real/blob/main/docs/sim2real/journal/2026-11-24_journal.md) et [journal du 25/11](https://github.com/Dash-organisation/dash-sim2real/blob/main/docs/sim2real/journal/2026-11-25_journal.md) ; plan du banc de courant du 26/11 (non publié).

## S12 · 30 novembre–6 décembre — Debout en MIT, jumeau mesuré, Set ref

Le 30/11, le robot tient debout seul en MIT et le jumeau est recalé sur des mesures ; STAND-06 tombe pourtant en arrière, ce qui mène au dossier des écarts E1–E10 et à une calibration fiable (Set ref).

- **Gains de boucle de courant** (testé, 30/11) — gains ÷2 et ÷4 repoussent l'oscillation ; retenu ≈ ÷2.4 et kd\_MIT ≤ 2. Unités du drive établies (A/rad ; 1 unité = 1.85 N·m/rad sur AKE90-8). Bug d'unités kp/kd corrigé au déploiement.
- **Jumeau mesuré** (testé, 30/11) — pesée \~14.4 kg, CoM au fil à plomb ≈ 9 mm en arrière du modèle ; plant `stand_xshape_measured.xml`, validations V1–V7. Le jumeau à gains figés tombe comme le robot.
- **Curseur bassin** (testé, 30/11) — IK en chaîne fermée, pied et torse à plat ; équilibre trouvé vers +79 mm, courants prédits ≈ mesurés.
- **Le robot tient debout seul en MIT** (testé, 30/11) — kp 300 / kd 1 (unités drive), harnais détendu. Nouvelle pose de référence.
- **STAND-06 sur le robot : chute en arrière** (testé, 02/12) — Léo-Paul l'a entraîné sur le plant mesuré (86/96 en simu). Dossier sim-to-real E1–E10 : E1 bloquant, ≈ 3° d'écart de torse aux mêmes angles codeur.
- **Zéro au démarrage → Set ref** (testé, 02–06/12) — `boot_probe` : l'AKE90-8 retrouve sa position à un secteur de 45° près ; gabarit + bouton Set ref. Calibration reproductible en service le 06/12.
- **DASH-02 : came vs courroie** (conçu, 04/12) — revue de 360 robots, critères et expériences proposés ; décision non prise.
- **STAND-06 rejoué** (testé, 06/12) — nouveau Home +70 mm, 6 runs, 4 vidéos ; la politique relâche la cuisse gauche (kp 20 en 0.2 s) puis tombe. Rapport pour Léo-Paul : plancher kp ≥ 100, symétrie, randomisation.

Sources : [journal du 30/11](https://github.com/Dash-organisation/dash-sim2real/blob/main/docs/sim2real/journal/2026-11-30_journal.md), [bilan du 30/11](https://github.com/Dash-organisation/dash-sim2real/blob/main/docs/sim2real/analysis/2026-11-30_analysis_status-review.md), [dossier sim-to-real du 02/12](https://github.com/Dash-organisation/dash-sim2real/blob/main/docs/sim2real/analysis/2026-12-02_analysis_sim2real-gaps.md), [journal du 06/12](https://github.com/Dash-organisation/dash-sim2real/blob/main/docs/sim2real/journal/2026-12-06_journal.md), [rapport STAND-06 du 06/12](https://github.com/Dash-organisation/dash-sim2real/blob/main/docs/sim2real/analysis/2026-12-06_analysis_stand06-on-robot.md) ; [étude DASH-02](../research/knee-belt/2026-12-04_dash02_knee-cam-vs-belt.md).

## S13 · 7–11 décembre — STAND-08 tient 20 s, début du rapport

Le 09/12, STAND-08 tient debout **20 s sans être touché, harnais détendu** (run S8) ; le critère est atteint dans trois essais sur huit, et deux limites matérielles sortent pour le rapport.

- **Léo-Paul : STAND-07 et STAND-08** (07–09/12) — rejeu hors ligne des départs mesurés de STAND-06, puis STAND-08 « planted hold » : plancher de kp par moteur (20 abductions, 125 cames et cuisses) ; 94/96 tenues de 30 s en simulation.
- **Carte du semestre** (doc, 07–08/12) — graphe Graphify des événements (non publié).
- **Plan du rapport v4 et gabarit LaTeX** (doc, 08/12) — contexte, objectifs, méthode, développements, résultats, discussion ; sections encore vides.
- **Runs STAND-08 sur le robot** (testé, 09/12) — `policy_cli` avec `--standing` / `--hung`, runs jusqu'à 20 s, pas de ramasse-miettes pendant un run. Huit essais de 20 s, critère atteint dans trois : S8 (20 s complets), S11 et S12 (arrêtés par la garde de rythme après 13 s, à 89.1 / 89.7 Hz, robot stable et non touché). Dans les cinq autres, S10 tombe en avant après 1.9 s ; S9, S13 et S14 n'arrivent à 20 s que parce que le robot est tenu à la main ; S15 est tenu aussi, puis le robot s'éteint après environ 14 s (batterie suspectée). S5 à S7, plus tôt ce jour-là, ont duré 10 s chacun ; ils ne sont pas comptés, car il n'y a pas de vidéo.
- **Deux limites matérielles** (constaté, 09/12) — **Pi 3B trop lent** : 91–95 Hz, 35–41 % de ticks en retard, ≈ 4 ms de politique par tick. **Cames qui bougent** : la jambe réelle peut être ailleurs que ce que dit le codeur ; amplitude non mesurée.
- **Figures et galerie** (doc, 09–10/12) — Léo-Paul cure les preuves et figures du semestre ; galerie de visuels (non publiée).

Sources : [journal du 09/12](https://github.com/Dash-organisation/dash-sim2real/blob/main/docs/sim2real/journal/2026-12-09_journal.md) ; [logs du 09/12](https://github.com/Dash-organisation/dash-sim2real/tree/main/docs/sim2real/logs/2026-12-09_runs) ; rapport du semestre, chapitre 5 (non publié) ; git du rapport et de `dash-sim2real`.

## S14 · 12–18 décembre — Runs perturbés, rapport et rangement

STAND-08 tient aussi 20 s quand on perturbe le robot ; le reste de la semaine va à la rédaction du rapport et au rangement des dépôts.

- **Runs perturbés de STAND-08** (testé, 16/12) — trois runs de 20 s pendant lesquels le robot est perturbé : A avec le bundle d'origine, B et C avec les planchers de gains des cames relevés (kp 125 → 200, kd 0.2 → 1), sans réentraînement. La politique va au bout des trois. Temps calme : 14 % en A, 35 % en B, 48 % en C ; en B, le torse part encore à −9.1° en arrière. Essai qualitatif : les perturbations ne sont ni mesurées ni identiques, et kp et kd ont changé ensemble.
- **Autres lancements du 16/12** (testé) — 17 lancements du bundle d'origine dans l'après-midi : 4 vont au bout, 9 sont coupés par la garde de rythme (boucle à ≈ 90 Hz), 4 ne démarrent pas.
- **Bilan de STAND-08** — sur les 11 essais présentés dans le rapport (huit le 09/12, trois le 16/12), le robot est resté debout plus de 10 s dans six : S8, S11 et S12 sans être touché, A, B et C sous perturbations.
- **Rapport** (doc, 13–18/12) — chapitre 2 le 13, chapitre 4 les 13 et 14, chapitres 3, 5 et 6 le 15, chapitres 1 et 7 et résumé le 16, puis relectures et figures.
- **Rangement des dépôts** (doc, 18/12) — `dash-reports` devient le seul endroit des rapports, des expériences et des logs bruts ; `docs/sim2real/` est rangé par date ; guide pour continuer l'entraînement ; études et journal publiés ici.
- **WALK-05** (conçu, 18/12) — réglages d'une marche lente sur le modèle xshape, pas encore entraînée.

Sources : [journal du 16/12](https://github.com/Dash-organisation/dash-sim2real/blob/main/docs/sim2real/journal/2026-12-16_journal.md) ; [logs du 16/12](https://github.com/Dash-organisation/dash-sim2real/tree/main/docs/sim2real/logs/2026-12-16_runs) ; rapport du semestre, chapitre 5 (non publié) ; git de `dash-sim2real`, de `dash-reports` et du rapport.

## Ouvert et prochaines étapes

Dans l'ordre du chapitre 7 du rapport.

- [ ] **Batterie** : lire son niveau sur le bus CAN du BMS et refuser de tenir debout si elle est faible.
- [ ] **Cames et tiges** : mesurer le jeu des pièces imprimées, fixer les cames, les pushrods et les tiges d'Achille, refaire la goupille et les trous de calibration, puis le zéro et Home.
- [ ] **IMU** : une fixation rigide.
- [ ] **Ordinateur** : un Raspberry Pi 5, si les cartes CAN et IMU sont compatibles. Cible : 99 Hz et 90 % des ticks sous 10 ms. Seconde option : une politique à 50 Hz.
- [ ] **Jumeau** : inclinomètre sur chaque segment, robot debout puis suspendu ; masse connue en mode MIT ; écart de 1.2° entre les deux semelles.
- [ ] **Banc** : un kill switch matériel et des poulies.
- [ ] **Répéter** : cinq essais de 20 s filmés, sans toucher le robot, tangage de départ entre −1 et +1°.
- [ ] **Rejouer S8–S14** dans le jumeau depuis les départs mesurés.
- [ ] **Entraînement** : ajouter le jeu, la boucle plus lente, le biais de l'IMU et une répartition variable de la charge, un par un, avec plusieurs seeds.
- [ ] **Poussées** : seulement quand la tenue debout est répétable.
- [ ] **Deux projets séparés** : les politiques sur ce robot d'un côté, un nouveau robot de l'autre (axes came et cuisse colinéaires, pied-lame après une mesure du frottement).

Pas repris dans le rapport : la cause de l'arrêt de télémétrie de S10 et du blocage de \~70 ms au départ. L'état de tous les écarts sim-to-real (E1 à E10) est dans [`docs/sim2real/README.md`](https://github.com/Dash-organisation/dash-sim2real/blob/main/docs/sim2real/README.md).

**Non documenté :** résultat de la démo du Robotics Day (13/11) ; contact ou non avec le robot pendant S5–S7 du 09/12.

## Sources et méthode

Reconstitué le 11/12 à partir du dossier du projet, complété le 18/12. Chaque semaine cite ses sources. Semaines académiques : S1 = 7 septembre, vacances 19–25 octobre.

- **Notion** (non publié) : Rapport hebdo, État de la situation (18/10), Retour midterm, The Plan, Inerties, Log Impressions, journal du 17/11.
- **Journaux sim-to-real** : [`docs/sim2real/`](https://github.com/Dash-organisation/dash-sim2real/blob/main/docs/sim2real/README.md) dans `dash-sim2real` (17/11 → 16/12).
- **Historique git** : `dash-sim2real`, `dash-reports`, `dash-cad` ; les anciens dépôts `DASH-01`, `DASH-01_leo` et `running_robot`, décrits dans [`HISTORY.md`](https://github.com/Dash-organisation/dash-sim2real/blob/main/HISTORY.md) ; `Recherches` et le dépôt du rapport (non publiés).
- **Études** : [`research/`](../research/README.md) (pied-lame, courroie de genou, Achille et xshape).
- **Rendus** (non publiés) : midterm V1/V2, présentation « explications », plan du rapport, rapport, carte du semestre.

Le dossier « Legged Robots Articles » n'était pas accessible ; il ne contient a priori que de la littérature.
