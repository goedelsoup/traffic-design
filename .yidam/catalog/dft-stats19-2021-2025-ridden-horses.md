---
name: "Department for Transport — road safety open data (STATS19), 2021–2025, collisions involving a ridden horse"
description: "Police-recorded injury collisions in Great Britain, 2021–2025, in which a vehicle was coded as a ridden horse: speed limit, area, number of vehicles, the horse's first point of impact, the other vehicles' manoeuvres, and the horse riders hurt by severity and speed limit."
type: dataset
obtained: true
retrieved: 2026-10-01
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
for the last 5 years; the same release as
[mobility scooter riders](dft-stats19-2021-2025-mobility-scooter-riders.md), whose scope
statement ("personal injury collisions on public roads that are reported to the police")
applies here too.

## What was read

Every vehicle row's `vehicle_type`, `first_point_of_impact` and `vehicle_manoeuvre`; every
casualty row's `casualty_type` and `casualty_severity`; and the collision's `speed_limit`,
`urban_or_rural_area`, `number_of_vehicles` and `collision_year`. Counts are this catalog's own
tally.

Code labels, from the data guide: `vehicle_type` 16 "Ridden horse", `casualty_type` 16 "Horse
rider", both "introduced in 1999 specification"; `first_point_of_impact` 0 "Did not impact",
1 "Front", 2 "Back", 3 "Offside", 4 "Nearside", 9 "unknown (self reported)", -1 "Data missing
or out of range"; `vehicle_manoeuvre` 13 "Over taking moving vehicle on its offside", 14
"Overtaking stationary vehicle on its offside", 15 "Overtaking on nearside (passengers side
nearest kerb)", 19 "Going ahead".

## Counts

**Collisions: 334** with at least one vehicle of type 16; by year 78, 72, 53, 63 and 68
(2021–2025). Speed limit 20 mph 17, 30 mph 119, 40 mph 38, 50 mph 13, 60 mph 146, 70 mph 1;
so 174 at 40 mph or less and 160 at 50 mph or more. Rural 284, urban 50. One vehicle 19, two
266, three or more 49.

**The horse's first point of impact (334 horses).** Did not impact 161; offside 71; back 64;
front 38; nearside 18; unknown or missing 15.

| Speed limit | Did not impact | Impact recorded | Back | Unknown or missing |
|---|---:|---:|---:|---:|
| 20–40 mph | 85 | 98 | 32 | 10 |
| 50–70 mph | 76 | 93 | 32 | 5 |

**The other vehicles (357).** Going ahead 231; overtaking (codes 13–15) 57, of which 35 of 193
at 20–40 mph and 22 of 164 at 50–70 mph.

**Horse riders hurt: 341**: 1 killed, 107 serious, 233 slight. At 20–40 mph 178 (56
serious, 122 slight); at 50–70 mph 163 (1 killed, 51 serious, 111 slight).

**The reader's odds ratios** (Woolf intervals), 50–70 mph against 20–40 mph: an impact
recorded rather than none, 0.94 (0.62–1.43); a rear impact against other recorded impacts,
1.10 (0.64–1.89); the other vehicle overtaking, 0.70 (0.39–1.25); a rider killed or seriously
hurt, 1.02 (0.65–1.61).

## Defects noticed

- **Injury only.** A near-miss, or a collision in which no one was hurt, is not recorded,
  so the files cannot reproduce a comparison of collisions against near-misses.
- **Led and driven horses.** Only "ridden horse" has a vehicle code; a led horse or a horse
  and carriage has no code of its own here, and a horse not ridden would not appear as type 16.
- **No passing distance, speed or traffic.** Nothing records how close or fast the other
  vehicle passed, or how much traffic used the road.
- **"Did not impact".** The code does not say whether the rider fell, the horse shied, or the
  injured person was someone else.
