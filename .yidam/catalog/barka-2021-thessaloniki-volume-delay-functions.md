---
name: "Barka and Politis 2021 — fitting volume delay functions at Greek urban roads"
description: "Calibration of the BPR, Conical, Akcelik and Modified Davidson volume delay functions to hourly speed–volume pairs on the Thessaloniki ring road (loop detectors, 2010–2011) and six city-centre arterials and collectors (48 hours of video, 2017): BPR fitted best on every section, with RMSE 2.58–5.09 km/h, but its exponent b ranged from 0.765 to 2.795, far below the 4 used by default."
type: paper
obtained: true
retrieved: 2026-10-01
location:
  - kind: url
    value: http://www.istiee.unict.it/sites/default/files/files/ET_2021_83_7.pdf
    description: publisher PDF, free to read, reached through the DOI
  - kind: url
    value: https://doi.org/10.48295/ET.2021.83.7
    description: DOI
---

R. E. Barka and I. Politis, "Fitting Volume Delay Functions under interrupted and
uninterrupted flow conditions at Greek urban roads." *European Transport \ Trasporti
Europei* (2021) Issue 83, Paper n° 7, 16 pp. Authors are from the title page; Crossref lists
only the first author. Title, journal, issue and year are from Crossref and the title page.
No licence is stated in the PDF.

## What was read

The whole paper, §§1–6 and Tables 1–11. Figures 1–7 were not read beyond what the text
reports. Equations were read only in words, as the PDF's text layer garbles them.

- **Purpose, §1.** "Volume delay functions have been widely applied in macroscopic traffic
  assignment (Kucharski and Drabicki, 2017) to define travel speed (or travel time) as a
  function of traffic volume."
- **BPR form, §2.1.** Speed u = u₀ / (1 + a·xᵇ), "where u= travel speed at road section,
  uo=free-flow speed, a,b= unknown parameters, x= V/C ratio". "It has been proved that the
  function tends to underestimate travel speeds for v/c ratios of less than 1 and to
  overestimate them for v/c ratios higher than 1". The typical values are cited as "(a=0.15,
  b=4)"; for Danish roads "b increases from 1.5 (two-lane roads) to 4 (multi-lane
  motorways)".
- **Data, §3.1.** Ring road: "detector data from 9 fixed traffic monitoring sites", hourly
  pairs "collected during 10 consecutive months from May 2010 to February 2011". City centre:
  data "measured throughout the year 2017 and consisted of hourly pairs of vehicle speeds and
  volumes, covering 48 consecutive hours", for "one main arterial, two secondary arterials and
  three main collectors". Table 2: 1056 records for the ring road; 48 or 32 per urban section.
- **Capacity, §3.3.** "The capacity of the Ring Road was assumed to be the 95th percentile of
  the observed hourly vehicle flows". It came to "5528 veh/h for the data set with an
  estimated free-flow speed of 95 km/h and 4544 veh/h for the remaining data set with an
  estimated free-flow speed of 105 km/h." Urban capacities were computed from saturation flow
  and measured signal timings.
- **Fits, Tables 5–11.** BPR (a, b; RMSE; R²): ring road type 1 "a= 0.149", "b= 1.025",
  3.965, 0.489; ring road type 2 "a= 0.124", "b= 0.765", 5.088, 0.277; main arterial
  "a= 0.344", "b= 1.020", 2.632, 0.395; secondary arterial type 1 "a= 2.244", "b= 2.795",
  4.274, 0.862; secondary arterial type 2 "a= 1.528", "b= 0.985", 2.985, 0.857; main
  collectors group 1 "a= 0.638", "b= 0.862", 2.698, 0.703; group 2 "a= 0.780", "b= 1.740",
  2.580, 0.860. Conical and Akcelik on the ring road: "The algorithm did not converge" for R².
- **Ring road, §4.1–4.2.** BPR is "almost linear (b=1.025), given that congestion was not
  reached"; for type 2 "the BPR model is unable to depict the decline in vehicle speeds that
  correspond to the congested traffic conditions, since the curve is relatively flat
  (b=0.765)".
- **Discussion, §5.** "The RMSE ranged from 2.58 to 5.09 indicating high accuracy in the
  prediction of vehicle speeds across all the examined facilities." For the ring road "b was
  shown to be noticeably lower than the values proposed for Denmark", Australia and Paris,
  "which were estimated to be 4, 2.64 and 7.15, respectively." "the coefficients were shown
  to differ significantly from the values proposed in literature".
- **Limitations, §6.** "In several road sections congestion was not reached and, therefore,
  the calibration led to flat curves which can not simulate the traffic conditions when
  volumes exceeds capacity." Data were hourly and per section, not per lane.

## Defects noticed

- **High accuracy with low R².** RMSE of 2.6–5.1 km/h is called high accuracy, but on the
  ring road BPR explained 49% and 28% of speed variance, and on the main arterial 40%.
- **Capacity from observed flows.** Taking the 95th percentile of observed flow as capacity
  makes v/c near or above 1 a matter of construction, and gave the ring-road set with the higher free-flow speed
  the lower capacity. Urban capacities come from a signal formula applied to mid-block
  sections.
- **Exponent below 1.** With b below 1 (three of seven fits) the curve is concave: speed falls
  fastest at low v/c and flattens as volume rises, the opposite of what the BPR form is meant
  to describe. [inference] The authors note only that such curves are "flat".
- **Small urban samples.** 32–48 hourly records per urban section, from two days; outliers near
  a pelican crossing were removed on one section.
- **"Recent" data.** The ring-road data are from 2010–2011, a decade before publication.
- **Davidson's μ fixed.** μ is 0.85 in every table although §2.4 calls it an unknown parameter.
- **Garbled equations.** The PDF's text layer loses the exponents, so the forms were read from
  the surrounding definitions.
