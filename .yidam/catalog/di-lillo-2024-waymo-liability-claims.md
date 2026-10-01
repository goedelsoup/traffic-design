---
name: "Di Lillo et al. 2024 — liability insurance claims of the Waymo Driver against a zip-code-matched human baseline"
description: "Third-party bodily injury and property damage liability claims per million miles for Waymo vehicles in Phoenix and San Francisco (2018–2023), by driving mode, against a Swiss Re private passenger vehicle baseline of over 600,000 claims and 125 billion miles (2016–2021) from the same zip codes."
type: paper
obtained: true
retrieved: 2026-10-01
location:
  - kind: url
    value: https://europepmc.org/article/PMC/PMC11305169
    description: Europe PMC full text (PMC11305169), read in full via the fullTextXML endpoint
  - kind: url
    value: https://doi.org/10.1016/j.heliyon.2024.e34379
    description: publisher DOI
---

L. Di Lillo, T. Gode, X. Zhou, M. Atzei, R. Chen and T. Victor, "Comparative safety
performance of autonomous- and human drivers: A real-world case study of the Waymo Driver."
*Heliyon* 10(14) (2024) e34379, July 2024. Authors, title, journal, volume, issue, article
number and date are from Crossref. The licence is CC BY-NC-ND 4.0, per the full text.

## What was read

The whole article: §§1–7, the data availability statement, the footnotes and the competing
interest declaration. Figure 2 was seen only through its caption and the numbers given in §5.

- **Affiliations.** Di Lillo, Zhou and Atzei list Swiss Reinsurance Company; Gode and Chen list
  Waymo LLC and the Casualty Actuarial Society; Victor lists Waymo LLC.
- **Measure, §2.** Third-party liability claims: "A liability claim is a request for
  compensation when someone is responsible for the damage to property or injury to another
  person, typically following a collision." Non-contact events are out of scope.
- **Data, §4.** Waymo miles and claims from 1 January 2018 to 1 August 2023 in four modes:
  manual, testing operations (TO, with an "autonomous specialist" in the driver's seat),
  rider-only (RO) and TO + RO. Baseline: "600,000 claims and over 125 billion miles of
  exposure", 2016–2021, vehicles registered in Waymo's operating zip codes; miles estimated
  from state VMT per vehicle. Significance means non-overlapping 95% intervals.
- **Results, §5,** claims per million miles, Waymo against baseline:
  - manual, 14,436,298 miles: bodily injury 0.55 vs 1.01 (95% CI [0.24, 1.09], not
    significant); property damage 2.22 vs 3.34, "significantly reduced by 34 %".
  - TO, 35,228,320 miles: bodily injury 0.09 vs 1.09; property damage 0.17 vs 3.17.
  - RO, 3,868,506 miles: bodily injury "0.00 vs 1.11 claims per million miles" (95% CI
    [0.000, 0.95] against [1.10, 1.12]); property damage 0.78 vs 3.26, "significantly reduced
    by 76 %".
  - TO + RO, 39,096,826 miles: bodily injury 0.08 vs 1.09 (93%); property damage 0.23 vs 3.17
    (93%).
- **Footnote 7.** A collision counts as TO "as long as the ADS was engaged at any time during
  the 5 s leading up to the impact."
- **Footnote 18.** The RO benchmarks cover "San Francisco region = 48 square miles; Phoenix
  region = 379 square miles".
- **§6.** "the Waymo ODD largely does not include freeway driving", while the human data may.

## Defects noticed

- **Competing interests.** Three of six authors list Waymo LLC, whose service is evaluated,
  and the baseline comes from the other authors' employer; the declaration reads "The authors
  declare that they have no known competing financial interests".
- **The headline RO injury result rests on zero claims.** Its upper bound, 0.95, sits just
  below the baseline's 1.10. With one claim in the same 3,868,506 miles, the exact Poisson
  upper bound would be about 1.44, overlapping the baseline (the reader's calculation).
- **The baseline is not like for like.** Even Waymo's human-driven manual mode had 34% fewer
  property damage claims than the baseline, so part of any gap is fleet, vehicle or route, not
  automation. The authors do not draw this contrast.
- **Location and years mismatched.** The baseline is matched on the registration zip code,
  not the crash site; it may include freeway miles that the RO service largely does not
  drive; and it covers 2016–2021 against Waymo's 2018–2023. The authors argue each mismatch
  makes the baseline conservative; none is tested.
- **Exposure estimated.** Human miles are a state average per registered vehicle, which the
  authors say is 1.18 times the San Francisco urban figure.
- **No road-user breakdown.** Claims are not split by who was harmed, so the paper says nothing
  about pedestrians or cyclists in particular.
- **Data not public.** "the liability claims data supporting this study cannot be made publicly
  available."
