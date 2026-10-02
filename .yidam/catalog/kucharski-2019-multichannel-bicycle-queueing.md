---
name: "Kucharski, Drabicki, Żyłka and Szarata (2019) — Multichannel queueing behaviour in urban bicycle traffic"
description: "A video pilot study of about 50 cyclist queues (160 cyclists) at one signalized crossing of a 3 m bidirectional cycleway in Krakow: how many side-by-side channels cyclists form, which channel each arrival joins, queue length per cyclist, start-up times after green, queue discharge time and first-in-first-out violations. European Journal of Transport and Infrastructure Research, read in full."
type: paper
obtained: true
retrieved: 2026-10-01
location:
  - kind: url
    value: https://doi.org/10.18757/ejtir.2019.19.2.4379
    description: publisher DOI
  - kind: url
    value: https://journals.open.tudelft.nl/ejtir/article/download/4379/4275
    description: publisher PDF, 26 pages, as read; no licence statement was found in the PDF
---

Rafał Kucharski, Arkadiusz Drabicki, Klaudia Żyłka and Andrzej Szarata, "Multichannel queueing
behaviour in urban bicycle traffic." *European Journal of Transport and Infrastructure
Research* 19(2) (2019) 116–141. Authors, title, journal, volume and issue are from Crossref;
the pages are from the PDF's running header.

## What was read

The whole paper. The figures were not seen as images; their values were taken only where the
text states them.

- **The site.** One signalized crossing on a cycleway that "is 3m wide with no additional
  widening on the approaches", "ca. 25m long", bi-directional and without lane markings. "The
  effective green signal phase for the cycleway is around 17s during the total cycle time of
  120s." "All the observed queues managed to discharge fully during a single green-signal
  phase" (§3, p. 122). One direction only, "westbound approach (towards the city centre) during
  the AM peak" (§3.1, pp. 122–123). Flows "of up to 400 cyclists per hour in each direction"
  (§3, p. 122). "We observed up to three parallel queue channels, which filled the cycleway
  width" (§3, p. 122).
- **The sample.** "160 cyclists in the city of Krakow (Poland) who formed 50 queues" (§1,
  p. 117). Video was processed "frame by frame"; distances to "ca. 0.5m" (§3.1, p. 123).
- **Channels.** "70% of observed Q(2,n) queues were of type Q(2,1)". Single-channel queues fall
  "to 50% for three-cyclist queues (i = 3) and to merely 10% for more than three cyclists".
  "The three-channel queues are observed for 20% of Q(4,n) queues and 44% of Q(5,n)." The mean
  number of channels "steadily increased from 1.3 for n = 2, to 2.33 for n = 5" (§4.1, p. 130).
- **Which channel.** "88% of observed cyclists enqueue to the first channel if they arrive
  second, yet this figure drops to 66% if cyclists arrive third and to 13% when they arrive
  fourth." "13 out of 15 cyclists arriving to Q(3,1) queue decide to form the second channel"
  (§4.3, p. 131). A logit model "should be treated as a proof-of-concept verification only"
  (§4.3, p. 131).
- **Length.** Within a channel the linear fit gives "the front axis position of the first
  cyclist equal to 0.74m, and 1.6m for each following cyclist (compared to 1.34m reported by
  (Raksuntorn & Khan, 2003))" (§4.4, p. 131). For whole queues "the average length per cyclist
  is around 1.1 meter" (§4.5, p. 132). Table 5: mean queue length 2.2, 3.4, 4.6 and 5.4 m for
  2, 3, 4 and 5 cyclists; "the observed length of a Q(3,n) queue varied from 1.5 to 6 meters".
  Conclusions: "5 queuing cyclists formed a multichannel queue of only 2.5 meters in length",
  against "the same, single-channel queue (6.5m)" (§5, p. 138).
- **Start-up.** "Cyclists within one channel react to the green signal onset sequentially,
  starting on average 0.6s after the preceding cyclist in the channel." The first cyclist's
  mean start was "1.0s and 1.1s for channels of two and three cyclists, against 0.8s and 0.9s
  for channels of four and five cyclists" (§4.6, p. 133). "the starting time of the first
  cyclist drops from an average of 1.5s for single-channel queues to below 1.0s for multichannel
  queues" (§4.6, p. 133).
- **Discharge.** "discharging time of a Q(5,1) queue is equal to 16s, while discharging time of a
  Q(5,3) queue equals 12s (of which the crossing time itself takes around 9s)". "multiple
  channels reduce the queue discharge time by ca. 5s for the observed queues of five cyclists"
  (§4.7, p. 134). The trend with queue size "does not seem to be significant" (§4.7, p. 134).
- **Order.** "49% of cyclists in the first channel discharged from a later (further) position
  that they arrived, 26% kept the same position (index) and 25% evacuated from an earlier
  position"; in the second and third channels "almost 75% evacuate from an earlier position
  overtaking other cyclist(s)" (§4.8, p. 135).
- **Design advice.** "extra widths should be envisaged at cycle crossing approaches (inlets), so
  that cyclists could form multichannel queues which are more efficient in terms of space
  utilization and discharge times" (§5, p. 139).
- **Earlier work, cited not read.** Raksuntorn and Khan (2003) reportedly found departure
  headways falling "from ca. 2.0 secs per cyclist after the green-signal onset, down to ca. 0.80
  secs after the departure of the fifth cyclist"; a lateral spacing of "0.42 to 1.47m (with a
  mean value of 0.72m)"; and a saturation flow of "1500 bicycles per one hour per one channel"
  (§2.3–2.4, pp. 120–121).

## Defects and cautions

- **A pilot.** The authors say results "cannot be of full statistical relevance" (§1.1, p. 118);
  one site, one direction, one peak, queues of at most seven. No significance tests are
  reported.
- **The 5 s rests on one queue.** Table 3 lists a single Q(5,1) observation, so the 16 s
  single-channel time is one queue.
- **Tables 6 and 7 share rows.** The rows for the 4th, 5th and 6th arrivals are identical in
  both tables (for the 4th: 4, 8, 3, 2, 1). By Table 4, only 2 cyclists arriving fourth joined
  the first channel and 18 joined the second or third. So Table 6's row of 18 belongs to Table
  7, and the first-channel percentages in §4.8 may be computed on wrong counts. That reading is
  made here, not in the paper. The text also cites Table 6 where Table 7 is meant.
- **Counts do not quite add.** Table 4's columns sum to 162 decisions, against "160 cyclists"
  and "almost 100 out of 150 enqueueing decisions". That arithmetic is done here.
- **Text and conclusions differ.** §4.6 gives the single-channel first start as 1.5 s; the
  Conclusions give "ca. 1.4 seconds".
- **Right-hand traffic.** Channels are numbered from the right curb and the authors expect the
  right channel to be chosen first; in left-hand traffic the mirror would be expected but was
  not observed.
