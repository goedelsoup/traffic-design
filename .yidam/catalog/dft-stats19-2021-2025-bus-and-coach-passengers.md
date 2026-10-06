---
name: "Department for Transport — road safety open data (STATS19), casualty and vehicle files 2021–2025, bus and coach passenger casualties"
description: "Police-recorded bus and coach passenger casualties in Great Britain, 2021–2025: severity by whether the passenger was boarding, alighting, standing or seated, age 65 and over, and whether the bus itself struck or was struck by anything, with the bus's manoeuvre where it was not; severity by age band within each position and event; and injury type and severity with the bus in a bus lane against the main carriageway."
type: dataset
obtained: true
retrieved: 2026-10-01
ttl_days: 365
location:
  - kind: url
    value: https://data.dft.gov.uk/road-accidents-safety-data/dft-road-casualty-statistics-casualty-last-5-years.csv
    description: casualty file, last 5 years, as read
  - kind: url
    value: https://data.dft.gov.uk/road-accidents-safety-data/dft-road-casualty-statistics-vehicle-last-5-years.csv
    description: vehicle file, last 5 years, as read
  - kind: url
    value: https://data.dft.gov.uk/road-accidents-safety-data/dft-road-casualty-statistics-collision-last-5-years.csv
    description: collision file, last 5 years, as read
  - kind: url
    value: https://assets.publishing.service.gov.uk/media/6ab2a71d997a4b2950cced58/dft-road-casualty-statistics-road-safety-open-dataset-data-guide-2025.xlsx
    description: open dataset data guide 2025 (code lists), as read
  - kind: url
    value: https://www.gov.uk/government/statistical-data-sets/road-safety-open-data
    description: gov.uk statistical data set page
---

Department for Transport, *Road safety open data*, the casualty, vehicle and collision files
for the last 5 years; the same release as
[taxi and private hire cars](dft-stats19-2021-2025-taxi-and-private-hire-cars.md).

**What was read:** every casualty row's `casualty_type`, `casualty_class`,
`bus_or_coach_passenger`, `casualty_severity` and `age_of_casualty`; for each such casualty,
the row of the vehicle it was in (`vehicle_type`, `first_point_of_impact`,
`vehicle_manoeuvre`); and the collision row's `number_of_vehicles`, `speed_limit` and
`urban_or_rural_area`. Counts are by this catalog's own tally.

Code labels, from the data guide, sheet 1: `casualty_type` 11 "Bus or coach occupant (17 or
more pass seats)". `casualty_class` 1 "Driver or rider", 2 "Passenger".
`bus_or_coach_passenger` 0 "Not a bus or coach passenger", 1 "Boarding", 2 "Alighting", 3
"Standing passenger", 4 "Seated passenger", 9 "unknown (self reported)", -1 "Data missing or
out of range". `first_point_of_impact` 0 "Did not impact", 1 "Front", 2 "Back", 3
"Offside", 4 "Nearside". `vehicle_manoeuvre` 2 "Parked", 3 "Waiting to go ahead", 4
"Slowing or stopping", 5 "Moving off", 7 "Turning left", 9 "Turning right", 19 "Going
ahead"; the guide notes this field is "data collected in or converted to the 2024 STATS19
specification". `casualty_severity` 1 "Fatal", 2 "Serious", 3 "Slight".

**The set.** Casualties with `casualty_type` 11 and `casualty_class` 2: 9,573. Every one
matched a vehicle row of `vehicle_type` 11. A further 992 type-11 casualties were drivers
and are left out. By year, 2021 to 2025: 1,569, 1,914, 2,198, 2,043 and 1,849.

| Bus or coach passenger | Casualties | Fatal | Serious | Slight | Age known | Aged 65+ |
|---|---:|---:|---:|---:|---:|---:|
| Boarding | 353 | 3 | 73 | 277 | 313 | 173 |
| Alighting | 474 | 1 | 94 | 379 | 408 | 147 |
| Standing | 2,553 | 10 | 465 | 2,078 | 2,383 | 910 |
| Seated | 5,769 | 2 | 634 | 5,133 | 5,340 | 1,246 |
| Not a bus passenger (code 0) | 62 | 0 | 14 | 48 | 53 | 16 |
| Unknown (self reported) | 85 | 0 | 3 | 82 | 36 | 4 |
| Missing | 277 | 0 | 35 | 242 | 182 | 54 |
| **All** | **9,573** | **16** | **1,318** | **8,239** | **8,715** | **2,550** |

Of the 2,550 aged 65 and over, 14 were killed and 539 seriously injured.

**Whether the bus itself impacted.** The bus's `first_point_of_impact` was 0 "Did not
impact" for 5,554 passenger casualties, front 2,487, back 253, offside 479, nearside 490,
unknown 178 and missing 132. The collision had `number_of_vehicles` 1 for 5,300.

| Bus did not impact | Casualties | Fatal | Serious | Slight |
|---|---:|---:|---:|---:|
| Boarding | 325 | 3 | 68 | 254 |
| Alighting | 407 | 1 | 83 | 323 |
| Standing | 2,192 | 10 | 411 | 1,771 |
| Seated | 2,474 | 1 | 240 | 2,233 |
| All | 5,554 | 15 | 826 | 4,713 |

Where the bus did not impact, 1,822 of 5,004 casualties with age known were aged 65 and
over, and 14 of the 15 killed were; the killed were aged 37, 67, 68, 69, 74, 78, 79, 81,
83, 86, 87, 88, 90, 90 and 97. Where it did impact, or impact was unknown or missing, there
were 4,019 casualties (1 fatal, 492 serious, 3,526 slight), of whom 728 of 3,711 with age
known were aged 65 and over.

The bus's manoeuvre where it did not impact: going ahead 2,173, slowing or stopping 1,360,
moving off 1,241, waiting to go ahead 210, turning right 174, parked 152, turning left 100,
other or unknown 144.

By the collision's speed limit, all 9,573: 20 mph 2,870, 30 mph 5,415, 40 mph 608, 50 mph
185, 60 mph 362, 70 mph 133. Urban 8,198, rural 1,375.

## Severity by age, within the same event

A later reading (2026-10-03) took the 9,573 passengers (`casualty_type` 11, `casualty_class`
2) with age known and position coded 1–4, and split them by age band, position and whether
the bus's `first_point_of_impact` was 0 "Did not impact" or 1–4. Killed or seriously injured
(KSI) is `casualty_severity` 1 or 2. Counts are this catalog's own tally.

| Bus did not impact | Under 65: n, KSI | 65–79: n, KSI | 80+: n, KSI |
|---|---|---|---|
| Standing | 1,228, 15.8% | 548, 22.1% | 283, 33.2% |
| Seated | 1,555, 8.0% | 433, 14.5% | 233, 18.0% |
| Boarding | 120, 15.8% | 91, 27.5% | 77, 31.2% |
| Alighting | 219, 16.9% | 69, 37.7% | 63, 25.4% |
| All four | 3,122, 12.0% (1 killed) | 1,141, 20.6% (6 killed) | 656, 26.8% (8 killed) |

Where the bus did impact, all four positions: under 65, 2,759, 11.3%; 65–79, 509, 16.1%;
80+, 148, 22.3%. Seated: 2,494, 11.0%; 440, 16.6%; 132, 17.4%.

`casualty_adjusted_severity_serious`, DfT's probability that a casualty would have been
coded serious under injury-based reporting, gives shares within 1.2 points of these
throughout.

The reader computed Mantel–Haenszel odds ratios for KSI, with Robins–Breslow–Greenland 95%
intervals:
- Bus did not impact, aged 65+ against under 65: stratified by position, 2.01 (1.71–2.35); by
  position × bus manoeuvre × sex, 2.00 (1.70–2.34). Aged 80+ against under 65: 2.47
  (2.00–3.04); 2.38 (1.92–2.95).
- Bus impacted, aged 65+ against under 65: by position, 1.63 (1.29–2.06); by position ×
  manoeuvre × sex, 1.64 (1.29–2.07). Aged 80+: 2.24 (1.49–3.37); 2.19 (1.44–3.33).

## By the bus's location: bus lane against main carriageway

Read in a later pass. Passenger casualties (`casualty_type` 11, `bus_or_coach_passenger` 1–4)
joined to their own vehicle, `vehicle_type` 11, with that vehicle's
`vehicle_location_restricted_lane` 2 "Bus lane or Busway" or 0 "On main carriageway (not in
restricted lane)"; the historic field is not used. 1,366 were in a bus lane, 1,007 of them in
London (`police_force` 1 or 48), and 7,471 on the main carriageway, 3,237 in London.

Urban areas only. Mantel–Haenszel odds ratios, bus lane against main carriageway, over
`collision_injury_based` × `speed_limit` × London:

| Measure | Bus lane | Main carriageway | MH odds ratio |
|---|---|---|---|
| Bus did not impact (of known impact) | 972 of 1,323 (73.5%) | 4,036 of 6,201 (65.1%) | 1.07 (0.93–1.23) |
| Standing (of standing or seated) | 505 of 1,127 (44.8%) | 1,889 of 5,693 (33.2%) | 1.26 (1.10–1.45) |
| Boarding or alighting | 204 of 1,331 (15.3%) | 544 of 6,237 (8.7%) | 1.78 (1.49–2.13) |
| Bus slowing, stopping or moving off (`vehicle_manoeuvre` 4, 5) | 637 of 1,328 (48.0%) | 2,271 of 6,211 (36.6%) | 1.37 (1.21–1.55) |
| Killed or seriously injured | 182 of 1,331 (13.7%) | 838 of 6,237 (13.4%) | 1.06 (0.88–1.26) |
| KSI, bus did not impact | 151 of 972 | 599 of 4,036 | 1.09 (0.89–1.33) |
| KSI, standing and bus did not impact | 89 of 445 | 307 of 1,651 | 1.15 (0.87–1.50) |

With the bus's stop-or-start manoeuvre added to the strata: no impact 1.00 (0.87–1.16), KSI
1.03 (0.86–1.23). The crude no-impact odds ratio, over `collision_injury_based` alone and all
areas, was 1.73 (1.52–1.97); London and the speed limit account for most of it.

## Defects noticed

- **"Bus lane or Busway" is one code**, so on-street bus lanes and segregated busways are
  not told apart, and the location says nothing of how much of a route is in a lane.
- **No exposure.** No passenger-kilometres or boardings, and no split of standing from
  seated travel, so these compare casualty mixes, not risks.
- **Bus and coach share one code.** Vehicles with 17 or more passenger seats are one type;
  city buses cannot be told from coaches.
- **"Did not impact" is not "no other vehicle".** It records that the bus's first point of
  impact was none; another vehicle may still have been involved, for example one the bus
  braked to avoid. Contributory factors were not read, so the cause of the braking or
  movement is not here.
- **Only police-reported incidents.** A passenger falling on a bus counts only if police
  record it as a reportable road incident; operators' own incident records were not read.
- **Converted manoeuvre field.** For 2021–2023 `vehicle_manoeuvre` was converted from the
  earlier specification.
- **Severity coding changed across forces.** Forces using injury-based reporting record more
  injuries as serious. The adjusted severity fields were not used.
