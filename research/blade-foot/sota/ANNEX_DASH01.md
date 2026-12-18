> **Status (added 2026-12-18):** state of the art of 21 to 22 September, made after the decision of 14 September and without reopening it. No blade foot was designed or built. The prices and the addresses were read in September 2026.
> **Date of the study:** 2026-09-22. **Language:** French.
> **Where things are now:** The cited documents belong to third parties and are not published: the names `sources/…` are listed with their addresses in [`SOURCES.md`](SOURCES.md). The working files `CONTRADICTIONS.md`, `OPEN_QUESTIONS.md`, `factcheck.md` and the briefs are not published.

# Annexe DASH-01 — ce qui est atteignable à 15.1 kg / 500 CHF / 2 semaines

Extrait resserré de `REPORT.md`, pour lecture rapide avant une décision d'achat ou de commande.
Toute grandeur cite son ID dans `catalog/*.md`. Contraintes rappelées de
`00_BRIEF_SOTA.md` §5 : masse 15.136 kg (mesurée), budget matière+fabrication 500 CHF, délai
indicatif ≈2 semaines, banc d'essai hors budget.

## Le fait qui compte le plus

Aucune lame de **sprint** commerciale n'est dimensionnée pour 15 kg. Des pieds prothétiques
pédiatriques à restitution d'énergie (usage général, pas sprint) existent et encadrent cette
masse — mais aucun n'a de prix documenté, et les deux seules estimations de presse disponibles
(convertie en CHF) placent une lame prothétique à 9–38× le budget, même à leur borne basse
(`E-PAR-016`, `E-PAR-017`). **Acheter est à écarter faute de prix, pas sur le principe.**

## Ce qui tient dans 500 CHF, aujourd'hui, avec un prix réellement lu

| voie | quoi | prix | source | statut budget |
|---|---|---|---|---|
| découpe plat commerce | plaque carbone prepreg 2 mm, 340×300 mm, Suisse | **CHF 85.75** | `E-FAB-012` | dans le budget, large marge |
| drapage maison | kit prepreg + consommables vide, four domestique | **£192.50** (~220 CHF, sans pompe) | `E-FAB-013` | dans le budget |
| détournement | branche d'arc Uukha 70 % C / 30 % verre | 475 EUR | `E-PRD-008` | dans le budget, hors budget si + montage |

Rien d'autre n'a de prix documenté dans ce budget : ni un pied prothétique (§ci-dessus), ni une
sous-traitance (Composiflex confirmé compétent, aucun devis obtenu, `E-FAB-017`), ni l'atelier
EPFL LPAC (coach nommé Gavin Waddell, MXH 020, coût horaire non publié, `E-FAB-024`/`E-FAB-025`).

## Le repère de raideur le plus défendable pour DASH-01

Conversion de la seule mesure indépendante disponible (Beck et al. 2016, 55 prothèses réelles,
18.0–42.8 kN/m linéaire, `E-PAR-008`) en raideur rotationnelle, via `k_θ = k_lin·d²` :

**≈50–1300 N·m/rad**, selon l'hypothèse de bras de levier (`E-MOD-001`, corrigé en vague C).
Recoupe par le bas la cible de la campagne close (150–1000 N·m/rad). **Réserve non négociable** :
`d` n'est pas mesuré directement, c'est `h·sin β` où `h` (hauteur de banc verticale) et `β`
(angle de charge) sont publiés mais ne sont pas la distance jusqu'à un pivot anatomique réel — à
traiter comme une hypothèse de modélisation, pas une mesure.

**Ne pas utiliser sans correction** la méthode de mise à l'échelle de l'Athlete Robot (Niiyama,
`E-ROB-001`) telle que publiée : extrapolée littéralement à 15.136 kg, elle donne 8 100–10 800
N/m — mais la formule publiée contient probablement une erreur de bras de levier (divisé au lieu
d'élevé au carré), même nature d'erreur que celle déjà attrapée par la red team de la campagne
close sur DASH-01. Corrigée, la même méthode donnerait plutôt ≈2 000–2 700 N/m (`E-MOD-018`).

## Le matériau par défaut, avec sa réserve

**Carbone standard modulus** (type T700S) plutôt que carbone haut de gamme ou verre S-2, pour
deux raisons : (1) à figure de mérite égale, l'intermediate modulus est *moins bon* qu'un
standard modulus — augmenter E sans augmenter σf proportionnellement pénalise le ressort
(`E-FAB-002`) ; (2) le budget de masse distale visé (≈40 g/jambe) suggère que la contrainte
dominante est la raideur par kilogramme (E/ρ), où le carbone domine le verre d'un facteur ≈3
(`E-FAB-007`). Réserve : si la contrainte dominante s'avère être la résistance à rupture plutôt
que la raideur au poids, le verre S-2 ou un hybride carbone/verre (brevet Össur, +34 % de
résistance à rupture pour une raideur comparable, `E-PAR-022`) serait mieux fondé — question non
tranchée par cette campagne.

## L'interface — ce qu'il ne faut jamais faire

Ne jamais percer un trou unique dans le stratifié en zone de moment fléchissant maximal
(concentration de contrainte Kt ≈ 3 à 6–8, `E-FAB-011`). Deux fabricants concurrents évitent
cette erreur indépendamment : Össur par adaptateur métallique creux + résine injectée
(`E-FAB-010`), Freedom Innovations par fixation pyramide intégrée sans perçage (`E-PRD-019`).

## Délai

Suter Kunststoffe (Suisse) : stock, expédition rapide. Easy Composites (UK) : délai
d'expédition international non chiffré dans cette campagne. Toute voie de sous-traitance ou
d'atelier EPFL reste `NOT DOCUMENTED` en délai — à demander avant d'engager le calendrier des
2 semaines.

## Aucun précédent amateur pour calibrer le risque

Recherche active dans les deux plus grandes communautés maker de prothèse (Hackaday.io, 5/5
projets = main/bras uniquement, `E-FAB-020` ; e-NABLE, même constat, `E-FAB-023`) : zéro projet
de lame de course trouvé. Même Van Phillips, fondateur du domaine, a procédé par essai-échec
physique répété (`E-FAB-009`). Un premier prototype doit être conçu comme jetable, pas comme
définitif — ce qui favorise la découpe de plat (itération rapide, peu coûteuse) sur le drapage
maison comme premier geste.
