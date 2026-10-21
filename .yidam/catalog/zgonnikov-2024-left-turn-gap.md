---
name: Zgonnikov 2024 — Left-turn gap acceptance in a driving simulator, with a drift-diffusion model
description: "Simulator study of 16 drivers making 1,878 far-side turns (left, in right-hand traffic) across one oncoming car at 4–6 s and 90–150 m, with a drift-diffusion model of the go/stay decision fitted to each driver. Read in full from Europe PMC."
type: paper
obtained: true
retrieved: 2026-10-01
location:
  - kind: url
    value: https://www.ebi.ac.uk/europepmc/webservices/rest/PMC10958748/fullTextXML
    description: Europe PMC full text (PMC10958748), CC BY 4.0, as read
  - kind: url
    value: https://doi.org/10.1177/00187208221144561
    description: publisher DOI
  - kind: url
    value: https://osf.io/x3ns6/
    description: the authors' OSF project, named in the paper's data-availability statement
  - kind: url
    value: https://osf.io/download/fqesa/
    description: the authors' OSF release (osf.io/x3ns6), data/measures.csv, one row per turn, as read
  - kind: url
    value: https://osf.io/download/5nksg/
    description: the authors' OSF release, Supplementary Information PDF, as read
  - kind: url
    value: https://osf.io/download/n5uwh/
    description: the authors' OSF project (GitHub add-on), data_and_model_analysis/02_stats.ipynb, the R notebook behind Tables 2 and 3, with its saved outputs, as read
---

A. Zgonnikov, D. Abbink and G. Markkula, "Should I Stay or Should I Go? Cognitive Modeling of
Left-Turn Gap Acceptance Decisions in Human Drivers." *Human Factors* 66(5) (2024) 1399–1413,
online 19 December 2022. Authors, title, journal, volume, issue, pages and dates are from
Crossref.

**What was read:**
- **Participants and setup** (Method): "Sixteen participants (mean age 27 (range: 22 to 34)
  years old; 10 male, 6 female)", licensed 8 years on average. Fixed-base simulator, 65-inch
  screen, Logitech G29 wheel, CARLA software, right-hand traffic.
- **Protocol**: drivers stopped fully at a stop line marked by a stop sign; "at the moment the
  driver stopped, an oncoming vehicle instantaneously appeared across the intersection at a
  distance of 90, 120, or 150 m", with initial time-to-arrival (TTA) 4, 5 or 6 s, and held
  constant speed (Table 1: 15 to 37.5 m/s). 120 left turns per driver; 1,878 analysed.
- **Results**: drivers went first in 47% of turns. "probability of a decision to go increased
  with initial time-to-arrival (z = 9.1, p < 0.001) and initial distance (z = 9.4, p <
  0.001)" (Table 2: estimates 1 and 1.4). Response time of "go" decisions "increased with
  initial time-to-arrival (t = 4.7, p < 0.001), but there was no evidence that it was affected
  by initial distance (t = −1.4, p = 0.16)" (Table 3). At 4 s and 90 m there were "only 11
  response times across 16 participants".
- **Model** (Equations 1–4): evidence accumulates at a rate α((TTA + βd) − θcrit) plus noise,
  until it reaches a boundary that shrinks as TTA falls; a normally distributed non-decision
  time is added. Eight free parameters, fitted per driver. In hold-one-condition-out
  cross-validation the predictions "still matched" the group data, "albeit less well";
  the worst condition was 4 s at 150 m (37.5 m/s).
- **Limitations** (Discussion): no response time for "stay" decisions; up to 15% of "go"
  trials may include a change of mind; the model does not cover the acceleration after a
  decision.

- **Released data** (OSF, measures.csv): the paper says "Supplementary information, data
  collection code, analysis scripts, and the data are available at https://osf.io/x3ns6/".
  The file has 1,878 rows from 16 subjects, with columns including tta_condition, d_condition,
  v_condition, is_go_decision, is_collision and min_distance. The go share computed here is
  0.470. By condition (TTA s, distance m, speed m/s: turns, go share, rows flagged
  is_collision): 4/90/22.5: 199, 0.055, 1. 4/120/30: 219, 0.215, 1. 4/150/37.5: 213, 0.535,
  6. 5/90/18: 226, 0.204, 0. 5/120/24: 196, 0.449, 2. 5/150/30: 202, 0.807, 3. 6/90/15: 203,
  0.394, 0. 6/120/20: 210, 0.671, 0. 6/150/25: 210, 0.914, 0. By TTA the go share is 0.273,
  0.476 and 0.663; by distance 0.218, 0.442 and 0.750. All 13 flagged rows are go decisions,
  with min_distance 0.99–4.09 m; the smallest min_distance among other go decisions is 5.54 m.
- **Supplementary Information** (p. 4): Table 1, "Model parameters fitted to individual
  participants and group-averaged data ("all")". The "all" row: α 1.14, β 0.04, θcrit 9.89,
  b0 0.90, k 0.29, τ 4.15, µND 0.37, σND 0.06. Across the 16 participants β runs 0.01–0.19.
- **Analysis notebook** (OSF, 02_stats.ipynb; code cells, no page numbers). The data loader
  standardises every predictor: "data$tta_condition <- scale(data$tta_condition)",
  "data$d_condition <- scale(data$d_condition)", "data$RT <- scale(data$RT)". The decision
  model is "glmer(decision ~ tta_condition + d_condition + (d_condition + tta_condition |
  subj_id), data, family = binomial)", with Stay as reference. Its saved output: "Number of
  obs: 1879"; "tta_condition 1.0445 0.1141 9.153"; "d_condition 1.3984 0.1492 9.371";
  intercept −0.2827. The RT model is fitted to go decisions only, with a random intercept
  ("Model with rnd2 fails to converge"): "Number of obs: 883"; intercept "-0.628820";
  "tta_condition 0.020211 0.005071 ... 3.986"; "d_condition -0.008337 0.005414 ... -1.540
  0.124". RT is scaled over all trials, stay decisions included, before the go rows are
  selected.
- **Recomputed scales** (from measures.csv, 1,878 rows): TTA mean 4.996 s, SD 0.8174 s;
  distance mean 119.95 m, SD 24.51 m; RT over all rows mean 1.545 s, SD 1.562 s; go-decision
  RT mean 0.540 s (882 rows).

- **Go probability in natural units** (computed here, 2026-10-21, from measures.csv, sha256
  cb7aad45…). Written down before running: convert the notebook's fixed effects by the
  predictors' means and standard deviations (n − 1, as R's scale()); expect predicted go
  shares within 0.10 of the observed in at least 7 of 9 conditions; refit a pooled logit with
  no driver effects and expect its slopes smaller, 0.8–1.25 per s and 0.035–0.057 per m.
  - Fixed part of the mixed model, a typical driver: logit P(go) = −13.51 + 1.278·TTA (s) +
    0.05705·d (m).
  - Pooled logit over all 1,878 turns: −11.12 + 1.076·TTA (SE 0.073) + 0.0465·d (SE 0.0025).
  - Predicted against observed go share, typical driver and pooled, in all 9 conditions within
    0.10. The largest gap is 5 s at 90 m: observed 0.204, predicted 0.121 and 0.174. Both slope
    ranges were met.
  - Added after the run: the time gap at which P(go) = 0.5 for an oncoming car held at one
    speed, −b0/(b_TTA + b_d·v), is 6.33, 5.59, 5.00 and 4.52 s at 15, 20, 25 and 30 m/s for
    the typical driver, and 6.27, 5.54, 4.97 and 4.50 s pooled.

**Defects noticed:**
- Sixteen young drivers in a fixed-base simulator. Each faced one oncoming car that appeared
  suddenly while they were stopped; real gaps arrive in a stream that drivers can watch.
- The paper does not state the coding of the condition variables in Tables 2 and 3. The
  analysis notebook shows they were z-scored, which the paper's −0.63 RT intercept had hinted
  at. The −0.63 is the go-only mean on a scale centred over all trials.
- The notebook's saved RT output (t = 3.986 for TTA; t = −1.540, p = 0.124 for distance) is
  not the paper's Table 3 as quoted in its text (t = 4.7; t = −1.4, p = 0.16). The decision
  output matches (z = 9.153 and 9.371 against 9.1 and 9.4). The notebook also reports 1,879
  decision rows and 883 go rows, one more of each than the released file.
- The go probability for each condition appears in the paper only in Figure 5. It was later
  computed from the released data instead.
- The is_collision column in the released data is not described in the paper or the SI.
  Here it is taken to mean that a turn came within about 5 m of the oncoming car, which fits
  the min_distance values but is not documented.
- The OSF folder also holds a parameter CSV with a slightly different group fit (α 1.166,
  β 0.045, θcrit 10.41); SI Table 1 is the version cited here.
- The pooled logit's standard errors treat 1,878 turns as independent, though each driver made
  about 120, so they are too small. The typical-driver equation is the fixed part of a model
  with driver effects, so it is not the share of a population of drivers who would go.
