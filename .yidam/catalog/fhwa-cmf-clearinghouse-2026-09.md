---
name: "FHWA Crash Modification Factors Clearinghouse — full database download (CSV, update of 15 September 2026), 10,178 CMF records"
description: "The Clearinghouse's whole database as one CSV, read by the cmf-clearinghouse connector; every CMF and standard error the corpus's nine CMF findings state checked against the record its study gave, with each record's star rating and method coding, and the database counted by jurisdiction."
type: dataset
obtained: true
retrieved: 2026-10-17
ttl_days: 365
location:
  - kind: url
    value: https://cmfclearinghouse.fhwa.dot.gov/cmf_data.php
    description: "data download page, \"Last Update: September 15, 2026\""
  - kind: url
    value: https://cmfclearinghouse.fhwa.dot.gov/cmf_datacsv.php?file=cmfclearinghouse.csv
    description: "the full CSV, 28,850,207 bytes (sha256 e9229433…); every record is committed in 26 columns as the connector's fixture (sha256 4baf01e7…)"
  - kind: url
    value: https://cmfclearinghouse.fhwa.dot.gov/cmf_datapdf.php?file=cmfdictionary.pdf
    description: data dictionary, which names each column
---

US Federal Highway Administration, *Crash Modification Factors Clearinghouse*, maintained for
FHWA by the UNC Highway Safety Research Center. The database was downloaded on 17 October
2026. The [cmf-clearinghouse connector](../capabilities/cmf-clearinghouse.py) reads it and
writes [its table](../computed/cmf-clearinghouse.yml).

## What was read

Each record is one CMF from one study. The columns read are:

- **accModFactor**, the CMF.
- **unAdjStanErrorCrf**, its standard error as a percentage of the crash reduction. For CMFs
  in the HSM, **adjStanErrorCrf** gives the HSM's adjusted value.
- **qualRating**, the star rating from 1 to 5. Negative codes mean the record cannot be
  rated.
- **typeMethodText**, the study design. **bai_14** says whether regression to the mean was
  addressed.
- **inFirstHSM**, bold or italics where the CMF is in the HSM's first edition.
- The countermeasure, crash type, severity and area type. The country and state fields,
  study title and year.

## Set before running

Each CMF a finding states was matched by hand to the record whose countermeasure, crash type,
severity, setting and source fit it. The match was then fixed by crfid in the connector's
check table. A CMF agrees when the record's value is within half a unit of the stated
figure's last decimal. A standard error is checked only where the finding states one.

## Result

All 40 stated CMFs agree with their records, and so do all 9 stated standard errors.
[verified]

| Finding | CMFs | Agree | SEs | Agree | Stars |
|---|---:|---:|---:|---:|---|
| Fayish & Gross LPI | 1 | 1 | 1 | 1 | 4 |
| HRT-18-044 LPI | 4 | 4 | 4 | 4 | 3–5 |
| NCHRP 841 advance yield line | 1 | 1 | 1 | 1 | 3 |
| NCHRP 841 PHB | 3 | 3 | 0 | — | 3–4 |
| NCHRP 841 refuge island | 1 | 1 | 1 | 1 | 4 |
| NCHRP 841 RRFB | 1 | 1 | 1 | 1 | 3 |
| NCHRP 1043 signal → roundabout | 17 | 17 | 0 | — | 2–4 |
| NCHRP 1043 TWSC → roundabout | 11 | 11 | 0 | — | 2–3 |
| NCHRP 1043 AWSC → roundabout | 1 | 1 | 0 | — | 2 |

**What the records add.**

- **Roundabout standard errors.** Every roundabout CMF has a standard error in its record.
  - Signal to roundabout, HSM rows: 0.52 (0.05), 0.22 (0.06), 0.99 (0.12), 0.40 (0.12),
    0.33 (0.04). HSM-adjusted SEs are about 0.01–0.02 larger.
  - Signal to roundabout, Gross et al.: 0.79 (0.05), 0.34 (0.06), 1.15 (0.09), 0.45 (0.10),
    0.58 (0.05), 0.26 (0.07), 0.76 (0.05), 0.34 (0.06), 1.07 (0.16), 0.37 (0.17),
    0.74 (0.09), 0.45 (0.12).
  - Two-way stop to roundabout: 0.56 (0.04), 0.18 (0.03), 0.29 (0.04), 0.13 (0.03),
    0.22 (0.06), 0.22 (0.10), 0.61 (0.10), 0.22 (0.10), 0.81 (0.09), 0.32 (0.12),
    0.88 (0.17).
  - All-way stop to roundabout: 1.03 (0.15), adjusted 0.18.
- **Source and design of the HSM roundabout rows.** All are study 53, titled "NCHRP Report
  572: Applying Roundabouts in the United States" (2007). All are coded "Before/after using
  empirical Bayes or full Bayes". The Gross et al. rows are study 286 (2012), coded the same.
- **Star ratings.** The HSM roundabout rows carry 2 or 3 stars. The two in italics in the
  HSM, 0.88 (crfid 235) and 1.03 (crfid 242), carry 2.
- **HSM rows the corpus does not state.** Two-way stop to roundabout:
  - urban, single or two lanes: 0.71 (0.09) and 0.19 (0.08) (crfids 231 and 232);
  - suburban, single or two lanes: 0.68 (0.07) and 0.29 (0.08) (crfids 236 and 237).
- **PHB with advance markings, pedestrian crashes.** Recommended 0.432 (SE 0.134, 4 stars,
  crfid 9021).

**The database.** The 10,178 records break down by star rating as:

| Stars | 5 | 4 | 3 | 2 | 1 | Cannot be rated |
|---|---:|---:|---:|---:|---:|---:|
| Records | 612 | 2,539 | 3,299 | 1,739 | 746 | 1,243 |

8,182 records name a jurisdiction. Of these, 7,121 (87%) are in the United States: 4,242 say
so in the country field and 2,879 list only US states. Canada has 261 and Denmark 199. No
other country has more than 121. 1,996 records name no jurisdiction. [verified]

## Defects noticed

- **Fayish & Gross coding (crfid 1993).** The record codes the design as "Before/after using
  empirical Bayes or full Bayes", says regression to the mean was addressed, and rates it 4
  stars. Its title field reads "…Using the Empirical Bayes Method", dated 2009. The published
  paper (TRR 2198, 2010) is titled "…Evaluated by a Before–After Study with Comparison
  Groups". In it, no SPF could be calibrated, so a comparison group was used, which the
  authors say cannot account for regression to the mean. The record also gives two after-years
  where the paper has three. So the record appears to describe an earlier draft's intended
  method, not the published one. [inference] The 4 stars rest partly on that coding.
  [inference]
- **PHB alone (crfid 9020).** The record codes 0.453 as "Regression cross-section". NCHRP 841
  derives it as a mean of a cross-sectional value and a before–after one.
- **Duplicates.** Study 290 (2011) repeats the Gross et al. values. A count of studies
  over the database would count them twice.
- **Free-text jurisdiction.** The country field mixes USA, U.S.A., United States, blanks, \N
  and lists of states. The connector normalises it, and records with neither field count as
  not stated.
