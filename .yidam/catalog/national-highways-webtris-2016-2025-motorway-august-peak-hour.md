---
name: "National Highways — WebTRIS traffic flow data, MIDAS 15-minute reports at 51 English motorway sites, 2016–2025, August peak hour against the weekday commuter peak hour"
description: "Per site and year, the busiest average clock hour of August against the busiest average clock hour of spring and autumn weekdays, in one direction of a motorway; whether the holiday month's peak hour beats the commuter peak, set before running, with cars, day of week, the school-holiday window and the 30 highest hours as checks."
type: dataset
obtained: true
retrieved: 2026-10-20
ttl_days: 365
location:
  - kind: url
    value: https://webtris.nationalhighways.co.uk/api/v1.0/sites
    description: "the WebTRIS site list as read for the fog reading (sha256 ff358e67…)"
  - kind: url
    value: "https://webtris.nationalhighways.co.uk/api/v1.0/reports/Daily?sites=1733&start_date=01012016&end_date=31122016&page=1&page_size=40000"
    description: "the daily 15-minute report for one site and year; the same 298 non-empty responses as the fog reading, concatenated in file order (sha256 c9990fc2…)"
---

National Highways, *WebTRIS*, read a second time. The files and the sites are those of the
[fog reading](national-highways-webtris-2016-2025-motorway-traffic-in-fog.md): 55 MIDAS
main-carriageway sites, each one direction of one carriageway, near ten English airports, on
the M1, M4, M5, M11, M23, M42, M56, M62 and M621. That reading summed the volumes by hour. No
profile by month, weekday or clock hour had been looked at before the test below was set.

## What was read

- **Hours.** The 15-minute rows for 2016–2019 and 2022–2025, summed to the local clock hour.
  An hour is complete with all four quarters present. Cars are the "0 - 520 cm" length band,
  complete when all four quarters have it.
- **Calendar.** English bank holidays from the Python `holidays` package.

## Set before running

- **Site-year.** One site in one calendar year.
- **Commuter reference.** Monday to Friday, not a bank holiday, in March–June and
  September–November. The mean volume at each clock hour; the commuter peak is the highest of
  the 24.
- **Holiday month.** Every day of August. The mean volume at each clock hour; the holiday
  peak is the highest of the 24.
- **Kept** if every clock hour has at least 20 complete August days and 60 complete
  reference days.
- **Primary.** R = holiday peak ÷ commuter peak for each site-year. The median R, with a 95%
  interval by bootstrap over sites, all of a site's years together, 1,000 draws.
- **Checks**, 400 draws each:
  1. Cars only.
  2. Day of week kept: the highest weekday × hour mean in August, over all seven days,
     against the highest weekday × hour mean in the reference.
  3. The school-holiday window, 22 July–31 August, in place of August.
  4. Design hours: the share of each site-year's 30 highest single hours that fall in
     22 July–31 August, a window of 11.2% of the year. Only site-years with at least 300
     days complete in all 24 hours.
  5. 2016–2019 and 2022–2025 apart.
  6. The busiest single August hour against the busiest single reference hour.
- **Reading rule.** An interval above 1 means August's average peak hour is heavier than
  the commuter peak at these sites; below 1, lighter; spanning 1, no difference shown.
- **Expectation.** 0.97–1.05 for all vehicles, and higher for cars.

## Primary result

| August peak ÷ commuter peak | Median | 95% interval | Site-years | Sites | Share above 1 |
|---|---:|---:|---:|---:|---:|
| **All vehicles** | **0.924** | **0.890–0.944** | 177 | 51 | 7% |

At these sites the busiest average hour of August carried about 92% of the busiest average
spring or autumn weekday hour. By the rule set before running, it is lighter. That is
below the expected range. Site-years ran from 0.634 to 1.145.

| Check | Median | 95% interval | Site-years | Share above 1 |
|---|---:|---:|---:|---:|
| 1. Cars only | 0.970 | 0.931–1.005 | 177 | 37% |
| 2. Day of week kept | 1.013 | 0.999–1.024 | 171 | 61% |
| 3. 22 July–31 August | 0.927 | 0.903–0.950 | 180 | 7% |
| 5a. 2016–2019 | 0.933 | 0.893–0.958 | 48 | 10% |
| 5b. 2022–2025 | 0.922 | 0.888–0.950 | 129 | 5% |
| 6. Busiest single hour | 0.966 | 0.952–0.977 | 177 | 18% |

**4. Design hours.** On average 12.5% (9.7–15.3%) of a site-year's 30 highest hours fell in
22 July–31 August, against the window's 11.2% of the year, over 144 site-years at 46 sites.
The busiest hours of the year are not gathered in the summer holiday.

Cars came nearer, at about 97%, as expected, but their interval also falls below 1. The
holiday month is not heavier for all vehicles in any of these checks. The August
day-of-week peak reaches the commuter one only because it is itself a weekday hour, as the
next section shows.

## Checks after the primary result

Added after the primary result to see where the August peak falls. They were not set
before running.

| Check | Median | 95% interval | Site-years |
|---|---:|---:|---:|
| August daily total ÷ reference weekday daily total | 1.014 | 0.995–1.024 | 177 |
| August daily total ÷ all reference-month days' daily total | 1.049 | 1.037–1.057 | 179 |

**Where the peak falls.** The highest weekday × hour cell of August was most often Tuesday
07:00–08:00, at 27 site-years, then Wednesday 16:00–17:00 at 18 and Wednesday 07:00–08:00 at
17. Friday 16:00–17:00 came fourth, at 13. In the reference the order was Tuesday
07:00–08:00 at 31, Thursday 16:00–17:00 at 20 and Wednesday 16:00–17:00 at 19. No Saturday
or Sunday hour was among the six most frequent August peak cells.

So at these sites August carries about 5% more traffic a day than spring and autumn on all
days, and about as much as their weekdays. It spreads the extra traffic over the day, and its
peak hour stays a weekday commuting hour, a little lighter than in term time.

## Defects noticed

- **Sites chosen for fog, not for holidays.** All sites are within 15 km of an airport, on
  motorways around London, Birmingham, Manchester, Liverpool, Bristol, Leeds and the East
  Midlands. No site lies
  on a holiday route to the South West, the Lake District or a port.
- **One direction at a time.** The peak hour of each carriageway is read alone, and the
  two directions of a road are not paired.
- **Measured traffic, not demand.** A congested commuter peak is capped by capacity, so the
  ratio is a ratio of flows. Where August's free-flowing peak runs at capacity, flow cannot
  show a larger demand.
- **The reference months include half-terms and Easter.** Their weekdays are in the
  reference. That would pull the commuter peak down a little and the ratio up.
- **Uneven years.** Most sites near Heathrow, Gatwick and Leeds hold data only from 2022.
- **Cars are a length band.** Vehicles under 5.2 m include most vans.
- **August is one month.** The DfT index sets August against a 5-year average of all days.
  This reading sets it against spring and autumn, so the daily figures are not the same
  measure.
