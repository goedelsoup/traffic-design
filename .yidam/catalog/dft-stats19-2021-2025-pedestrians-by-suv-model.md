---
name: "Department for Transport — road safety open data (STATS19), 2021–2025, pedestrians hit by a car in single-vehicle collisions, by SUV class of model"
description: "Police-recorded pedestrian casualties in Great Britain, 2021–2025, in collisions involving one car and no other vehicle, with the car's generic make and model sorted by the reader into large SUV or 4x4, mid-size SUV, small crossover and other cars; killed or seriously injured and killed shares, and odds ratios stratified by speed limit, area, light, pedestrian age, car age and reporting system."
type: dataset
obtained: true
retrieved: 2026-10-04
ttl_days: 365
location:
  - kind: url
    value: https://data.dft.gov.uk/road-accidents-safety-data/dft-road-casualty-statistics-collision-last-5-years.csv
    description: collision file, last 5 years, as read
  - kind: url
    value: https://data.dft.gov.uk/road-accidents-safety-data/dft-road-casualty-statistics-vehicle-last-5-years.csv
    description: vehicle file, last 5 years, as read
  - kind: url
    value: https://data.dft.gov.uk/road-accidents-safety-data/dft-road-casualty-statistics-casualty-last-5-years.csv
    description: casualty file, last 5 years, as read
  - kind: url
    value: https://assets.publishing.service.gov.uk/media/6ab2a71d997a4b2950cced58/dft-road-casualty-statistics-road-safety-open-dataset-data-guide-2025.xlsx
    description: open dataset data guide 2025 (code lists), as read
  - kind: url
    value: https://www.gov.uk/government/statistical-data-sets/road-safety-open-data
    description: gov.uk statistical data set page
---

Department for Transport, *Road safety open data*, the collision, vehicle and casualty files
for the last 5 years; the same release and selection of collisions as
[pedestrians by car propulsion](dft-stats19-2021-2025-pedestrians-by-car-propulsion.md).

## What was read

Collisions with `number_of_vehicles` 1 and a single vehicle row with `vehicle_type` 9 "Car";
in them every pedestrian casualty (`casualty_class` 3) with its `casualty_severity` and
`age_of_casualty` (0–15, 16–64, 65+, unknown); the car's `generic_make_model` and
`age_of_vehicle` (0–3, 4–7, 8+ years, unknown); the collision's `speed_limit`,
`urban_or_rural_area`, `light_conditions` (daylight against all others) and
`collision_injury_based`. Cars whose model is redacted, missing or "-1" are left out. Counts
are this catalog's own tally.

**The tiers are the reader's, not the data's.** The data carry no body type. Models were
assigned by their `generic_make_model` string, as written in the data:

- **Large SUV or 4x4 (L):** LAND ROVER DISCOVERY, LAND ROVER DEFENDER, LAND ROVER RANGE ROVER, LAND ROVER RANGE ROVER SPORT, LAND ROVER RANGE ROVER VELAR, VOLVO XC90, AUDI Q7, AUDI Q8, BMW X5, BMW X6, BMW X7, MERCEDES GLE CLASS, MERCEDES ML CLASS, MERCEDES GL CLASS, MERCEDES GLS CLASS, MERCEDES G CLASS, PORSCHE CAYENNE, TOYOTA LANDCRUISER, MITSUBISHI SHOGUN, VOLKSWAGEN TOUAREG, KIA SORENTO, HYUNDAI SANTA FE, TOYOTA HILUX, MITSUBISHI L200, FORD RANGER, NISSAN NAVARA, ISUZU D-MAX, JEEP GRAND CHEROKEE, JEEP CHEROKEE, SKODA KODIAQ, PEUGEOT 5008, SEAT TARRACO, NISSAN X-TRAIL, MITSUBISHI OUTLANDER, JAGUAR F-PACE, TESLA MODEL X, AUDI E-TRON, BMW IX, LEXUS RX 400, LEXUS RX 450.
- **Mid-size SUV (M):** NISSAN QASHQAI, FORD KUGA, KIA SPORTAGE, VOLKSWAGEN TIGUAN, HYUNDAI TUCSON, HONDA CR-V, HONDA CRV, TOYOTA RAV4, LAND ROVER RANGE ROVER EVOQUE, LAND ROVER FREELANDER, LAND ROVER DISCOVERY SPORT, BMW X3, BMW X4, AUDI Q5, AUDI SQ5, VOLVO XC60, PEUGEOT 3008, MERCEDES GLC CLASS, SKODA KAROQ, SEAT ATECA, RENAULT KADJAR, MAZDA CX-5, MG HS, VAUXHALL GRANDLAND, PORSCHE MACAN, SUBARU FORESTER, LEXUS NX 300, TESLA MODEL Y, VOLKSWAGEN ID4, SKODA ENYAQ, AUDI Q4, MERCEDES EQC CLASS, SKODA YETI, DACIA DUSTER, SUZUKI VITARA, SUZUKI GRAND VITARA, VAUXHALL ANTARA, JEEP COMPASS, HYUNDAI IX35, CUPRA FORMENTOR.
- **Small crossover (S):** NISSAN JUKE, VAUXHALL MOKKA, PEUGEOT 2008, RENAULT CAPTUR, TOYOTA C-HR, KIA NIRO, VOLKSWAGEN T-ROC, HYUNDAI KONA, FORD PUMA, FORD ECOSPORT, SEAT ARONA, SKODA KAMIQ, VOLKSWAGEN T-CROSS, AUDI Q2, AUDI Q3, BMW X1, BMW X2, MERCEDES GLA CLASS, MERCEDES GLB CLASS, VOLVO XC40, MINI COUNTRYMAN, VAUXHALL CROSSLAND, KIA STONIC, KIA XCEED, MITSUBISHI ASX, MAZDA CX-3, MAZDA CX-30, HONDA HR-V, MG ZS, HYUNDAI BAYON, JEEP RENEGADE, LEXUS UX 250, VOLKSWAGEN TAIGO, RENAULT ARKANA, SUZUKI JIMNY, SUZUKI SX4, MERCEDES EQA CLASS, JAGUAR E-PACE.
- **Other cars (N):** every other identified model. The most frequent are the FORD FIESTA
  (2,068 pedestrians), VAUXHALL CORSA, FORD FOCUS, VOLKSWAGEN GOLF and VAUXHALL ASTRA; none
  of the 80 most frequent is an SUV by the reader's judgement.

Of the listed names, 36 of 40 large, 39 of 40 mid-size and 38 of 38 small occur among the
pedestrian casualties.

## Counts

| Tier | Pedestrians | KSI | Share | Killed | Share |
|---|---:|---:|---:|---:|---:|
| L | 2,086 | 712 | 34.1% | 51 | 2.44% |
| M | 4,985 | 1,544 | 31.0% | 97 | 1.95% |
| S | 3,932 | 1,220 | 31.0% | 59 | 1.50% |
| N | 37,554 | 12,225 | 32.6% | 683 | 1.82% |

Pedestrians aged 0–15: L 558 (183 KSI, 32.8%; 5 killed), M 1,561 (450, 28.8%; 7), S 1,243
(347, 27.9%; 0), N 10,754 (3,030, 28.2%; 32). Aged 65 and over: L 332 (179, 53.9%; 14), M 811
(380, 46.9%; 48), S 633 (285, 45.0%; 26), N 5,575 (2,714, 48.7%; 252).

**The reader's odds ratios** against N (Mantel–Haenszel): crude; then stratified by speed
limit, area, light and pedestrian age band; then also by car age band and reporting system.

| Tier | Outcome | Crude | Stratified | + car age and reporting |
|---|---|---|---|---|
| L | KSI | 1.07 (0.98–1.18) | 1.08 (0.98–1.19) | 1.10 (0.9995–1.21) |
| L | Killed | 1.35 (1.01–1.80) | 1.34 (0.99–1.83) | 1.29 (0.94–1.78) |
| M | KSI | 0.93 (0.87–0.99) | 0.95 (0.89–1.01) | 0.95 (0.89–1.02) |
| M | Killed | 1.07 (0.86–1.33) | 1.14 (0.91–1.43) | 1.15 (0.91–1.46) |
| S | KSI | 0.93 (0.87–1.00) | 0.95 (0.89–1.02) | 0.97 (0.90–1.05) |
| S | Killed | 0.82 (0.63–1.08) | 0.91 (0.69–1.20) | 0.95 (0.71–1.28) |

Within pedestrian age bands, fully stratified: L against N, KSI, aged 0–15 1.28
(1.07–1.54), 16–64 0.97 (0.85–1.11), 65+ 1.29 (1.02–1.62); killed, aged 0–15 3.75
(1.24–11.34) on 5 deaths, 16–64 1.42 (0.94–2.13), 65+ 0.87 (0.47–1.62). M against N: KSI
aged 16–64 0.89 (0.80–0.97); killed aged 65+ 1.50 (1.07–2.10). No other age-band ratio for M
or S excluded 1; S has no child deaths, so that ratio is undefined.

## Defects noticed

- **Tiers by name.** Model generation, trim, mass and front height are not recorded; a name
  such as TOYOTA RAV4 spans several generations of different size.
- **Many comparisons.** Seventeen age-band ratios were defined; five intervals exclude 1,
  against about one expected by chance at the 5% level, so some may be chance.
- **Single-car collisions only**, as in the propulsion catalog, and no exposure: these are
  severities given a strike, not strike rates.
