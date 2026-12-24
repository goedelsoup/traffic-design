"""engine-pack: the corpus's models, parameters and conformance fixtures, as city-engine reads them.

Writes $YIDAM_OUT/.yidam/computed/engine-pack.json against city-engine's
schema/engine-pack.schema.json (pack_format 1), and
$YIDAM_OUT/.yidam/computed/engine-pack-omissions.yml naming every parameter node and model left
out, with the reason. Standard library only; deterministic for a given input tree.

Two parts, held to one rule:
- Models and parameter sets are generated from the `parameter` class: every parameter node at
  `verified` or `inference` whose unit and distribution the schema can carry, grouped by the
  model it is a parameter-of and by its `parameter_set`.
- Scenarios, fixtures, effects and the IDM's ring-refit and Lankershim sets are curated below.
  The corpus holds them as prose, not as typed properties, so each entry quotes the text it
  rests on.
Every source the pack records, generated or curated, is checked as city-engine's check-spans
checks it: the span appears verbatim in the node file, a text carrying the tier's tag lies
within 600 bytes of it, and no span carries [open]. A curated entry that fails stops the run; a
generated parameter that fails is omitted and listed.

The method is in .yidam/decisions/engine-pack.yml.
"""

import json
import os
import re

CORPUS = ".yidam/corpus/"
REACH = 600  # city-engine crates/pack/src/spans.rs TIER_SPAN_REACH, bytes

# Corpus unit → schema unit. A unit not here has no SI conversion in the engine, and its
# parameter is omitted rather than passed through.
UNITS = {
    "m": "m",
    "s": "s",
    "m/s": "m/s",
    "km/h": "km/h",
    "m/s²": "m/s^2",
    "dimensionless": "1",
    "s/s": "1",
    "P/m²": "1/m^2",
    "s⁻¹": "1/s",
    # Added with city-engine's schema at 85d59ec; see .yidam/decisions/engine-pack-schema-units.yml.
    "m⁻¹": "1/m",
    # Added with city-engine's schema at 7a2ca34; see .yidam/decisions/engine-pack-social-force-1995.yml.
    "m²/s²": "m^2/s^2",
    "°": "deg",
    # Added with city-engine's schema at 097b804; see .yidam/decisions/engine-pack-widened-units.yml.
    # Bare g/km is not here: it does not say per vehicle.
    "%": "%",
    "percent": "%",
    "ft": "ft",
    "mi": "mi",
    "mile": "mi",
    "d": "d",
    "days": "d",
    "yr": "yr",
    "years": "yr",
    "°C": "degC",
    "µg/m3": "ug/m^3",
    "µg/m³": "ug/m^3",
    "dB": "dB",
    "dB/°C": "dB/degC",
    "g km-1 vehicle-1": "g/(veh*km)",
    "minutes/week": "min/week",
    # Mapped for the sneakers of HCM 2000 lane-group capacity; see .yidam/decisions/engine-pack-outstanding.yml.
    "veh": "veh",
    # Added with city-engine's schema at dabc23f0 and 6b1e52df; see .yidam/decisions/engine-pack-units-and-positions.yml.
    "ft/s": "ft/s", "mph": "mph",
    # The fastest-path coefficient A carries R's unit; the pack's unit is A's, and the set says R's.
    "mph, with R in ft": "mph",
}

# A corpus unit that names its argument's unit too, and what a set holding it says of that.
UNIT_CONTEXT = {
    "mph, with R in ft": "A is in mph with the radius R in ft, as the source states it; the corpus does not restate it in SI.",
}

# model_family → the levels the model serves.
FIDELITY = {
    "microscopic-simulation": ["micro"],
    "cellular-automaton": ["micro"],
    "agent-based": ["micro"],
    "macroscopic-flow": ["macro", "meso"],
    "analytical-procedure": ["macro"],
    "statistical": ["macro"],
}

# Parameter names the engine already binds by (city-engine crates/conformance/src/binding.rs),
# fixed by the interim pack. Every other parameter is named from its file stem.
NAMES = {
    "parameter/intelligent-driver-model-v0.yml": "v0",
    "parameter/intelligent-driver-model-t.yml": "time_headway",
    "parameter/intelligent-driver-model-a.yml": "max_acceleration",
    "parameter/intelligent-driver-model-b.yml": "comfortable_deceleration",
    "parameter/intelligent-driver-model-delta.yml": "acceleration_exponent",
    "parameter/intelligent-driver-model-s0.yml": "jam_distance",
    "parameter/intelligent-driver-model-s1.yml": "jam_distance_sqrt_term",
    "parameter/intelligent-driver-model-vehicle-length.yml": "vehicle_length",
    "parameter/weidmann-speed-density-function-v-f.yml": "free_speed",
    "parameter/weidmann-speed-density-function-gamma.yml": "shape_constant",
    "parameter/weidmann-speed-density-function-d-max.yml": "jam_density",
    "parameter/cell-transmission-model-delta.yml": "wave_speed_ratio",
    "parameter/hcm-pedestrian-critical-gap-walking-speed-younger.yml": "walking_speed",
    "parameter/hcm-pedestrian-critical-gap-walking-speed-elderly.yml": "walking_speed",
}

# ── curated ───────────────────────────────────────────────────────────────────

IDM = "model/intelligent-driver-model.yml"
WEIDMANN = "model/weidmann-speed-density-function.yml"
SUGIYAMA = "finding/sugiyama-2008-jam-without-bottleneck.yml"
RING = "finding/idm-ring-table-i-simulation.yml"
SEYFRIED = "finding/bottleneck-specific-flow-experiments.yml"
GHM = "model/gazis-herman-maradudin-dilemma-zone.yml"
NCHRP_731 = "finding/nchrp-731-brake-response-deceleration.yml"
NCHRP_731_TAG = "[verified] Source: [NCHRP Report 731](../../catalog/nchrp-731.md)."
DISCHARGE = "finding/lankershim-queue-discharge.yml"
FREE_START = "finding/idm-red-light-start-stop.yml"
SIGNAL_CYCLE = "finding/lankershim-signal-cycle.yml"


def src(node, span, tier_span=None, note=None):
    s = {"node": node, "span": span}
    if tier_span is not None:
        s["tier_span"] = tier_span
    if note is not None:
        s["note"] = note
    return s


def par(name, value, unit, tier, source, symbol=None, valid_range=None):
    p = {"name": name}
    if symbol is not None:
        p["symbol"] = symbol
    p.update({"value": value, "unit": unit, "tier": tier, "source": source})
    if valid_range is not None:
        p["valid_range"] = valid_range
    return p


TABLE_I_CARRIED = src(IDM, "- δ = 4; s0 = 2 m; s1 = 0; vehicle length 5 m.", "Table I values [verified]:")
REFIT_EXAMPLE = src(
    IDM,
    "For example, v0 50 km/h, T 0.6 s, a 1.5 m/s², b 3.0 m/s² and s0 1 m gave a uniform speed of",
    "So, refitted, the model reproduces all three quantities. Doing so needs a time headway\n"
    "  about a third of the freeway value and half the jam distance, as the shorter-T guess\n"
    "  supposed. [inference]",
)
UNPINNED = "fixes only T\n  and s0. [inference]"
BOTH_GRID_VALUES = "Passing sets take both of the grid's values (1.0 and 1.5 for a; 2.0 and 3.0 for b)."

LANKERSHIM = "finding/idm-urban-arterial-fit.yml"
LANKERSHIM_TAG = "[verified] Source: the pooled block"
LANKERSHIM_TS0 = src(LANKERSHIM, "From a city start it gives T 1.114 s, s0 2.983 m,", LANKERSHIM_TAG)
LANKERSHIM_ABV = src(LANKERSHIM, "a 3.814 m/s², b 1.086 m/s² and v0 19.99 m/s (72 km/h), with an RMS gap error of 4.63 m.",
                     LANKERSHIM_TAG)
LANKERSHIM_OTHER_START = "From Table I it gives T 1.129 s, s0 2.938 m, a 4.541, b 0.943 and v0 19.74, at 4.63 m too."
LANKERSHIM_HELD = src(LANKERSHIM, "with δ = 4 and s1 = 0, and fitted by Nelder–Mead within v0 5–40 m/s, T 0.1–4 s, s0",
                      "0.1–8 m, a 0.1–6 m/s² and b 0.1–8 m/s². [verified]", "Held fixed in the fit, not fitted.")
UNPINNED_LANKERSHIM = "Not pinned by following data: the two starts reach the same error 0.73 m/s² apart in a and 0.14 in b."
FOLLOWING_A = (
    "Fitted to cars following a leader, not to a car with no one ahead; for a queue's head, or any car "
    "starting on a clear road, see free_start_max_acceleration.")
FREE_START_A = src(
    FREE_START, "with a of 1.90 m/s² at the median (1.32–2.46), one fit at a bound, and v0 of 13.8 m/s at the",
    "median. [verified] Source: free_start_fits.", (
        "The median a of the IDM's free-road start fitted to each of 240 starts from a standstill to 8 m/s "
        "with no vehicle within 60 m ahead, 1.32–2.46 from the 10th to the 90th percentile. Each start was "
        "fitted with its own v0, a median 13.8 m/s, not with this set's v0, and the pooled fit to following "
        "never set it. For the first car away from a standstill, as a queue's head; the other cars keep "
        "max_acceleration."))


def other_start(lo, hi, tag=LANKERSHIM_TAG):
    return {"min": lo, "max": hi, "tier": "verified", "source": src(
        LANKERSHIM, LANKERSHIM_OTHER_START, tag,
        "The range spans the city start and the Table I start, which reach the same 4.63 m RMS error.")}


TK_CITY_SPAN = "v0 54 km/h, T 1.0 s, s0 2 m, δ 4, a 1.5 m/s² and b 2.0 m/s², valid \"for cars, only\". [verified]"
TK_CITY = src(IDM, "v0 54 km/h, T 1.0 s, s0 2 m, δ 4, a 1.5 m/s² and b 2.0 m/s²", TK_CITY_SPAN)
FREE_EVENT = src(
    FREE_START, "8 m/s and a stop from 8 m/s to standstill. One is free when no vehicle is within 60 m ahead",
    "are 240 free starts and 1,341 led, and 163 free stops and 1,541 led. [verified]", (
        "The finding's rule for a free event: a start or stop counts as free when no vehicle is within 60 m "
        "ahead throughout it. A selection threshold chosen for the analysis, not a look-ahead fitted to drivers; "
        "free_start_max_acceleration was fitted to the starts it selects."))


# Sets the parameter class does not hold, by model. The ring refit is stated in the IDM node's
# prose, from the refit block of .yidam/computed/idm-ring.yml; the Lankershim fit in its finding's,
# from the pooled block of .yidam/computed/ngsim-arterial.yml; NCHRP 731's means in its finding's.
# The last is in .yidam/decisions/engine-pack-signal-questions.yml.
# Treiber and Kesting's city column, from the IDM node's prose, and the 60 m free-event rule are in
# .yidam/decisions/engine-pack-outstanding.yml.
CURATED_SETS = {
    IDM: [
        {
            "id": "sugiyama-ring-refit",
            "label": "One of the seven sets traffic-design's idm-ring refit found to reproduce Sugiyama's ring",
            "context": "Refitted to Sugiyama et al.'s 230 m ring; the ring fixes T and s0 and leaves v0, a and b unpinned.",
            "parameters": [
                par("v0", 50, "km/h", "inference", REFIT_EXAMPLE, "v0", {
                    "min": 50, "max": 120, "tier": "inference",
                    "source": src(IDM, "passing sets range from 50 to 120 km/h", UNPINNED)}),
                par("time_headway", 0.6, "s", "inference", REFIT_EXAMPLE, "T", {
                    "min": 0.5, "max": 0.6, "tier": "verified",
                    "source": src(IDM, "Seven sets passed all four, every one with T of 0.5 or 0.6 s and s0 of 1 m. [verified]")}),
                par("max_acceleration", 1.5, "m/s^2", "inference", REFIT_EXAMPLE, "a", {
                    "min": 1.0, "max": 1.5, "tier": "inference",
                    "source": src(IDM, "and over both values of a and of b.", UNPINNED, BOTH_GRID_VALUES)}),
                par("comfortable_deceleration", 3.0, "m/s^2", "inference", REFIT_EXAMPLE, "b", {
                    "min": 2.0, "max": 3.0, "tier": "inference",
                    "source": src(IDM, "and over both values of a and of b.", UNPINNED, BOTH_GRID_VALUES)}),
                par("acceleration_exponent", 4, "1", "verified",
                    dict(TABLE_I_CARRIED, note="Carried unchanged from Table I; the refit grid varies only v0, T, a, b and s0."), "δ"),
                par("jam_distance", 1.0, "m", "inference", REFIT_EXAMPLE, "s0"),
                par("jam_distance_sqrt_term", 0, "m", "verified",
                    dict(TABLE_I_CARRIED, note="Carried unchanged from Table I."), "s1"),
                par("vehicle_length", 5.0, "m", "verified",
                    dict(TABLE_I_CARRIED, note="Carried unchanged from Table I."), "l"),
            ],
        },
        {
            "id": "lankershim-2005-pooled-fit",
            "label": "The IDM fitted to car following on one signalized Los Angeles arterial, pooled over 2,015 segments",
            "context": (
                "Lankershim Boulevard, 16 June 2005, 8:30–9:00 a.m., primarily congested; one street, one "
                "morning peak, one signal plan. Fitted to the gap from a city start. T and s0 are pinned to "
                "within 0.02 s and 0.05 m; a, b and v0 are not. Not a general urban set: the IDM node reads "
                "city streets at T of about 1.0–1.4 s and s0 of about 1.5–3 m [inference], and a of about 2 "
                "for the first car away and 2.5–4 behind it, with b of about 1.5–2, from this one arterial. "
                "Its a was fitted to following; free_start_max_acceleration is the a fitted to free starts, "
                "for a car with no one ahead."),
            "parameters": [
                par("v0", 19.99, "m/s", "verified", dict(LANKERSHIM_ABV, note=(
                    "Above every speed the followers reach, so a setting the data never test, not a desired speed "
                    "(the finding, [inference]). The IDM node gives v0 to the street's speed limit.")),
                    "v0", other_start(19.74, 19.99)),
                par("time_headway", 1.114, "s", "verified", LANKERSHIM_TS0, "T", other_start(1.114, 1.129)),
                par("max_acceleration", 3.814, "m/s^2", "verified",
                    dict(LANKERSHIM_ABV, note=f"{UNPINNED_LANKERSHIM} {FOLLOWING_A}"), "a", other_start(3.814, 4.541)),
                par("free_start_max_acceleration", 1.90, "m/s^2", "verified", FREE_START_A, "a",
                    {"min": 1.32, "max": 2.46, "tier": "verified", "source": src(
                        FREE_START, "with a of 1.90 m/s² at the median (1.32–2.46)",
                        "median. [verified] Source: free_start_fits.",
                        "The 10th to 90th percentile of the 240 single-start fits, a spread between starts.")}),
                par("free_start_clear_distance", 60, "m", "verified", FREE_EVENT),
                par("comfortable_deceleration", 1.086, "m/s^2", "verified", dict(LANKERSHIM_ABV, note=UNPINNED_LANKERSHIM),
                    "b", other_start(0.943, 1.086)),
                par("acceleration_exponent", 4, "1", "verified", LANKERSHIM_HELD, "δ"),
                par("jam_distance", 2.983, "m", "verified", LANKERSHIM_TS0, "s0", other_start(2.938, 2.983)),
                par("jam_distance_sqrt_term", 0, "m", "verified", LANKERSHIM_HELD, "s1"),
                par("vehicle_length", 5.0, "m", "verified", dict(TABLE_I_CARRIED, note=(
                    "Carried from Table I for the engine's uniform cars. The fit used each leader's recorded "
                    "length, which enters s0 directly.")), "l"),
            ],
        },
        {
            "id": "treiber-kesting-2013-city-cars",
            "label": "Treiber and Kesting's typical IDM values for cars in city traffic, Table 11.2 as corrected in their errata",
            "context": (
                "The textbook authors' typical values for cars in city traffic, not a fit: neither the book's errata "
                "nor their simulator page says what data the values rest on. Valid for cars only; the table's one "
                "truck column is for freeways, so no truck set for city streets is held. Its T of 1.0 s sits at the "
                "low end of the 1.0–1.4 s the IDM node reads from published city fits [inference]. Beside "
                "lankershim-2005-pooled-fit, which is one arterial's morning peak; neither is offered as the city."),
            "parameters": [
                par("v0", 54, "km/h", "verified", TK_CITY, "v0"),
                par("time_headway", 1.0, "s", "verified", TK_CITY, "T"),
                par("max_acceleration", 1.5, "m/s^2", "verified", dict(TK_CITY, note=(
                    "The errata's correction: 1.5, not the printed 1.0.")), "a"),
                par("comfortable_deceleration", 2.0, "m/s^2", "verified", TK_CITY, "b"),
                par("acceleration_exponent", 4, "1", "verified", TK_CITY, "δ"),
                par("jam_distance", 2, "m", "verified", TK_CITY, "s0"),
                par("jam_distance_sqrt_term", 0, "m", "verified", dict(TABLE_I_CARRIED, note=(
                    "Carried from Table I: Table 11.2 gives no s1.")), "s1"),
                par("vehicle_length", 5.0, "m", "verified", dict(TABLE_I_CARRIED, note=(
                    "Carried from Table I for the engine's uniform cars: Table 11.2 gives no vehicle length.")), "l"),
            ],
        },
    ],
    GHM: [
        {
            "id": "nchrp-731-first-to-stop",
            "label": "NCHRP 731's means for the first driver per lane to stop after yellow onset",
            "context": (
                "Over 80 signalized approaches in five US states, through vehicles at 15 mph or more with no "
                "queue. Only drivers who chose to stop were measured, so the set says how a driver who stops "
                "brakes, not where drivers choose between stopping and going; the finding reads it as biased "
                "toward drivers comfortable with stopping [inference]. Whether drivers' choices follow the "
                "model's x_0 and x_c is [open] in the model node. Means only: the finding states no "
                "distribution, and the two inputs are negatively correlated, so independent draws from the "
                "stated spreads would make drivers at both extremes more common than they were."),
            "parameters": [
                par("perception_reaction_time", 1.0, "s", "verified", src(
                    NCHRP_731, "first vehicle to stop after yellow onset had a mean brake-response time of 1.00 s",
                    NCHRP_731_TAG,
                    "Brake response from yellow onset, read as the model's δ by the model node (\"That validates "
                    "δ = 1 s and a ≈ 3 m/s² as central values\", [inference]). SD 0.37 s; 15th to 85th percentile "
                    "0.68 to 1.33 s; n 2,422."), "δ"),
                par("deceleration", 3.07, "m/s^2", "verified", src(
                    NCHRP_731, "10.08 ft/s² (3.07 m/s²; SD 2.83; 15th to 85th percentile 7.32 to 12.89 ft/s²; n 2,458).",
                    NCHRP_731_TAG,
                    "The mean deceleration of drivers who stopped, as the finding states it in m/s². The SD and "
                    "percentiles are stated in ft/s² only and are not converted here: SD 2.83, 15th to 85th "
                    "percentile 7.32 to 12.89 ft/s². Drivers who decelerated harder took longer to brake."), "a"),
            ],
        },
    ],
}

SUGIYAMA_TAG = "20 km h−1\" and kept its size and speed. [verified]"
RING_RUN = "Table I draws; figures are taken over the last 300 s. [verified]"
RING_SEED_NOTE = (
    "The draw is Python's random.Random(1). Over seeds 1–50 the 22-car ring settles into one jam "
    "with eight cars stopped (26 draws) or two jams with none (24); seed 1 gives two jams. The "
    "engine's generator is not Python's, so the same seed draws a different start. The reference "
    "fixtures hold in every draw, so any seed serves them."
)


def ring_scenario(cars, cars_source, settled=False):
    return {
        "id": f"idm-ring-{cars}-settled" if settled else f"sugiyama-ring-{cars}",
        "kind": "idm-ring",
        "parameters": [
            par("ring_length", 230, "m", "verified", src(SUGIYAMA, "ring of 230 m.", SUGIYAMA_TAG)),
            par("cars", cars, "veh", "verified", cars_source),
            par("perturbation", 0.1, "m", "verified", src(
                RING, "starting at the model's uniform equilibrium, each displaced by up to ±0.1 m (seed 1; seeds", RING_RUN)),
            par("seed", 1, "1", "verified", src(
                RING, "starting at the model's uniform equilibrium, each displaced by up to ±0.1 m (seed 1; seeds", RING_RUN,
                RING_SEED_NOTE)),
            par("time_step", 0.05, "s", "verified", src(
                RING, "Ballistic update with a 0.05 s step, for 1200 s, or 7200 s for the", RING_RUN)),
            par("duration", 7200 if settled else 1200, "s", "verified", src(
                RING, "Ballistic update with a 0.05 s step, for 1200 s, or 7200 s for the", RING_RUN,
                "7200 s, at which every Table I draw has settled into one end state; the reference fixtures "
                "hold in every draw at this length." if settled else
                "1200 s, the length of Sugiyama's refit runs; at 1200 s some Table I draws have not settled.")),
            par("window", 300, "s", "verified", src(RING, "figures are taken over the last 300 s. [verified]")),
        ],
    }


SEYFRIED_TAG = "metre per second at 0.8 to 1.2 m, \"a small but systematic increase\". [verified]"
SEYFRIED_N60 = "With 60 people, specific flow was 1.61, 1.86, 1.90, 1.93 and 1.97 persons per"
SEYFRIED_WIDTHS = "Widths ran from 0.8 to 1.2 m, with 20, 40 or 60 people starting at 3.3 persons/m²."
SEYFRIED_FLOWS = {"0-8": (0.8, 1.61, "1.61"), "0-9": (0.9, 1.86, "1.86"), "1-0": (1.0, 1.9, "1.90"),
                  "1-1": (1.1, 1.93, "1.93"), "1-2": (1.2, 1.97, "1.97")}
WEIDMANN_AT_1_5 = "0.81 m/s, 60% of free speed. [inference]"
ARRIVAL_NOTE = (
    "Expected to fail against weidmann-1993, and recorded as a result: mechanism/egress-width-bottleneck.yml "
    "reads Weidmann's free-walking peak (about 1.23) as a placid crowd's and Seyfried's 1.6–1.9 as a "
    "purposeful laboratory crowd's, so that a specific flow chooses an arrival condition more than a door "
    "[inference]. Which condition a design should assume is open there. No set in the corpus models the "
    "purposeful crowd."
)

DISCHARGE_TAG = "1,640–1,790. [verified]"
DISCHARGE_RULES_TAG = "58 of them\n  northbound into the second intersection. [verified]"
DISCHARGE_TIMING = (
    "Headways are timed rear to rear at the line, as Agent and Crabtree timed rear wheels over the stop bar. "
    "The line is where traffic first enters the intersection's zone, not the painted stop bar; heads stood "
    "a median 4.0 m before it [inference]. Positions in the data are smoothed over ±0.5 s.")
DISCHARGE_HEAD = "A queue begins with a head standing at least 3 s within 10 m of the line, through a red or a blocked junction."
DISCHARGE_HELD = (
    "A car held up past the line is dropped with every car behind it, so the measure is discharge into a "
    "road that let the counted cars through. Read along the queues' heads, that road was mostly clear: "
    "at the line with 58 of the 106 queues, 57 heads reached the next line 208 m on without standing "
    "(the finding). So a clear exit downstream matches the street. No signal phases are in the data, so "
    "the scenario has no green onset to start from: the measure runs from the head's moving off.")

RING_22 = src(SUGIYAMA, "Twenty-two cars began cruising at about 30 km/h, almost evenly spaced, on a flat single-lane",
              SUGIYAMA_TAG)
RING_23 = src(SUGIYAMA, "With 23 cars, a jam formed again at the", "same speed. [verified]")

SCENARIOS = [
    ring_scenario(22, RING_22),
    ring_scenario(23, RING_23),
    ring_scenario(22, RING_22, settled=True),
    ring_scenario(23, RING_23, settled=True),
    {"id": "weidmann-curve", "kind": "speed-density-curve", "parameters": []},
    {"id": "weidmann-at-1-5", "kind": "speed-density-point", "parameters": [
        par("density", 1.5, "1/m^2", "inference", src(WEIDMANN, "At 1.5 P/m², the formula gives about", WEIDMANN_AT_1_5)),
    ]},
] + [
    {"id": f"seyfried-bottleneck-{key}", "kind": "level-bottleneck", "parameters": [
        par("width", width, "m", "verified", src(
            SEYFRIED, "metre per second at 0.8 to 1.2 m", SEYFRIED_TAG, "Five widths in 0.1 m steps, one per stated flow.")),
        par("people", 60, "persons", "verified", src(SEYFRIED, SEYFRIED_N60, SEYFRIED_TAG)),
    ]}
    for key, (width, _, _) in SEYFRIED_FLOWS.items()
] + [
    {"id": "lankershim-queue-discharge", "kind": "signal-queue-discharge", "parameters": [
        par("first_position", 4, "1", "verified", src(DISCHARGE, "From the fourth position on, 318 headways in 106 queues have a mean of",
                                                      DISCHARGE_TAG, DISCHARGE_TIMING)),
        par("min_through_cars", 4, "veh", "verified", src(
            DISCHARGE, "106 hold a run of at least four through cars from the head", DISCHARGE_RULES_TAG,
            "A queue counts only with at least four through cars from its head, so that a fourth position exists.")),
        par("head_standing_time", 3, "s", "verified", src(
            DISCHARGE, "A queue's head\n  stood at least 3 s within 10 m of the line", DISCHARGE_RULES_TAG, DISCHARGE_HEAD)),
        par("head_distance", 10, "m", "verified", src(
            DISCHARGE, "A queue's head\n  stood at least 3 s within 10 m of the line", DISCHARGE_RULES_TAG, DISCHARGE_HEAD)),
        par("move_off_within", 5, "s", "verified", src(
            DISCHARGE, "moved off within 5 s of the car ahead", DISCHARGE_RULES_TAG,
            "A car behind the head counts while it stood in the same lane before the head moved off and "
            "moved off within 5 s of the car ahead.")),
        par("held_past_line_window", 10, "s", "verified", src(
            DISCHARGE, "A car\n  that stops within 10 s past the line is dropped, and so are the cars behind it.",
            DISCHARGE_RULES_TAG, DISCHARGE_HELD)),
        par("standing_speed", 0.5, "m/s", "verified", src(DISCHARGE, "a car stands below 0.5 m/s.", "only, in each queue's leading run of through cars. [verified]")),
        par("cycle_length", 100.5, "s", "verified", src(
            SIGNAL_CYCLE, "line up best at a cycle of 100.5 s, with a", "is at most 0.17. [verified]", (
                "The one cycle the street's queue heads moved off on, common to all six entry lines. It is not "
                "a timing plan: the data hold no phases or green durations, so the scenario states no green."))),
    ]},
    {"id": "seyfried-bottleneck-widths", "kind": "level-bottleneck-widths", "parameters": [
        par("width_min", 0.8, "m", "verified", src(SEYFRIED, SEYFRIED_WIDTHS, "[verified] With 60 people, specific flow was")),
        par("width_max", 1.2, "m", "verified", src(SEYFRIED, SEYFRIED_WIDTHS, "[verified] With 60 people, specific flow was")),
    ]},
]

REFIT_BANDS_TAG = "Seven sets passed all four, every one with T of 0.5 or 0.6 s and s0 of 1 m. [verified]"
REFIT_BAND_NOTE = (
    "One of four bands traffic-design's idm-ring calculator set around Sugiyama's figures; the band "
    "is the calculator's choice, stated in the model node."
)


def sugiyama_fixture(id_, scenario, measure, target):
    return {"id": id_, "finding": SUGIYAMA, "kind": "empirical", "model": IDM,
            "parameter_sets": ["table-i", "sugiyama-ring-refit"], "scenario": scenario, "measure": measure,
            "target": target}


def band_source(span):
    return src(IDM, span, REFIT_BANDS_TAG, REFIT_BAND_NOTE)


EVERY_DRAW = (
    "Holds in every draw: over seeds 1–50 at 7200 s the jams move at 13.6 km/h in the one-jam state and "
    "12.3 in the two-jam state with 22 cars, and 13.6 and 12.8 with 23."
)
MEAN_BOTH = (
    "Holds in every draw: 7.0 km/h in the one-jam state and 7.1 in the two-jam state. The band is the "
    "stated 7.0–7.1 widened by half a unit in the last digit, as the harness widens a stated value."
)


def ring_fixture(id_, scenario, measure, target, tolerance=None):
    f = {"id": id_, "finding": RING, "kind": "reference-implementation", "model": IDM,
         "parameter_sets": ["table-i"], "scenario": scenario, "measure": measure,
         "target": dict(target, unit="km/h")}
    if tolerance is not None:
        f["tolerance"] = tolerance
    return f


def wave_band():
    return {"band": [-14, -12], "tier": "inference",
            "source": src(RING, "- The jams are slower: 12–14 km/h against about 20 km/h.",
                          "[inference] Source: [Sugiyama et al. 2008]",
                          "Upstream, so negative in the engine's convention. " + EVERY_DRAW)}


# Dropped by .yidam/decisions/engine-pack-three-questions.yml, and listed in the omissions.
OMITTED_FIXTURES = [
    {"fixture": f"idm-ring-22-{m}", "reason": (
        f"the {what} takes one figure in each of the ring's two end states ({figures}), and a fixture cannot "
        "name the state a draw ends in; a band joining them would admit unsettled figures no settled draw gives")}
    for m, what, figures in [
        ("min-speed", "slowest car", "0 and 2.1–2.2 km/h"),
        ("speed-sd", "spread across cars", "6.7 and 3.7 km/h"),
    ]
]


WEIDMANN_PEAK = src(
    WEIDMANN, "(Eq. 18). [verified] Its maximum, 1.225 P/(m·s) at D = 1.75 P/m² and v = 0.70 m/s,",
    "is reproduced numerically from Eq. 18. [inference]")


def weidmann_fixture(id_, scenario, measure, value, stated, unit, source):
    return {"id": id_, "finding": WEIDMANN, "kind": "derivation", "model": WEIDMANN,
            "parameter_sets": ["weidmann-1993"], "scenario": scenario, "measure": measure,
            "target": {"value": value, "stated": stated, "unit": unit, "tier": "inference", "source": source},
            "tolerance": {"kind": "stated-precision"}}


FIXTURES = [
    sugiyama_fixture("sugiyama-22-wave-speed", "sugiyama-ring-22", "wave_speed", {
        "value": -20, "stated": "20", "band": [-23, -17], "unit": "km/h", "tier": "verified",
        "source": src(SUGIYAMA, "It moved backward \"with a velocity of roughly", SUGIYAMA_TAG,
                      "Upstream, so negative in the engine's convention (ground frame, direction of travel positive)."),
        "band_source": band_source("- a wave moving upstream at 17–23 km/h.")}),
    sugiyama_fixture("sugiyama-23-wave-speed", "sugiyama-ring-23", "wave_speed", {
        "value": -20, "stated": "20", "band": [-23, -17], "unit": "km/h", "tier": "verified",
        "source": src(SUGIYAMA, "With 23 cars, a jam formed again at the", "same speed. [verified]",
                      "Same speed as with 22 cars."),
        "band_source": band_source("- a wave moving upstream at 17–23 km/h.")}),
    sugiyama_fixture("sugiyama-22-cruise-speed", "sugiyama-ring-22", "equilibrium_speed", {
        "value": 30, "stated": "30", "band": [25, 35], "unit": "km/h", "tier": "verified",
        "source": src(SUGIYAMA, "Twenty-two cars began cruising at about 30 km/h, almost evenly spaced, on a flat single-lane",
                      SUGIYAMA_TAG,
                      "Compared, as the idm-ring calculator does, with the model's uniform equilibrium speed at the ring's spacing."),
        "band_source": band_source("- uniform speed 25–35 km/h;")}),
    sugiyama_fixture("sugiyama-22-stopped-cars", "sugiyama-ring-22", "stopped_max", {
        "value": 5, "stated": "five", "band": [3, 8], "unit": "veh", "tier": "verified",
        "source": src(SUGIYAMA, "ring of 230 m. Small headway fluctuations grew, and after about 3 minutes a jam of five",
                      SUGIYAMA_TAG,
                      "With Table I parameters this depends on the draw: about half of all 22-car draws stop eight "
                      "cars and the rest none, so either outcome is inside or outside the band by chance "
                      "(finding/idm-ring-table-i-simulation.yml)."),
        "band_source": band_source("- three to eight cars stopped;")}),
    sugiyama_fixture("sugiyama-22-fastest-car", "sugiyama-ring-22", "max_speed", {
        "band": [35, 45], "unit": "km/h", "tier": "verified",
        "source": src(IDM, "- fastest car 35–45 km/h;", REFIT_BANDS_TAG,
                      "The 40 km/h the band surrounds is stated in catalog/sugiyama-2008.md, not in a node, so only the band is exported."),
        "band_source": band_source("- fastest car 35–45 km/h;")}),
    ring_fixture("idm-ring-22-wave-speed", "idm-ring-22-settled", "wave_speed", wave_band()),
    ring_fixture("idm-ring-23-wave-speed", "idm-ring-23-settled", "wave_speed", wave_band()),
    ring_fixture("idm-ring-22-equilibrium-speed", "idm-ring-22-settled", "equilibrium_speed", {
        "value": 7.8, "stated": "7.8", "tier": "inference",
        "source": src(RING, "- The model's uniform speed at the ring's spacing is 7.8 km/h, and its cars average about",
                      "[inference] Source: [Sugiyama et al. 2008]",
                      "The uniform equilibrium does not depend on the draw.")},
        {"kind": "stated-precision"}),
    ring_fixture("idm-ring-22-mean-speed", "idm-ring-22-settled", "mean_speed", {
        "band": [6.95, 7.15], "tier": "verified",
        "source": src(RING, "The mean speed was 7.0–7.1 km/h in both.",
                      "gave a single jam with nine cars stopped. [verified]", MEAN_BOTH)}),
    weidmann_fixture("weidmann-peak-specific-flow", "weidmann-curve", "peak_specific_flow", 1.225, "1.225", "1/(m*s)", WEIDMANN_PEAK),
    weidmann_fixture("weidmann-density-at-peak", "weidmann-curve", "density_at_peak", 1.75, "1.75", "1/m^2", WEIDMANN_PEAK),
    weidmann_fixture("weidmann-speed-at-peak", "weidmann-curve", "speed_at_peak", 0.7, "0.70", "m/s", WEIDMANN_PEAK),
    weidmann_fixture("weidmann-speed-at-1-5", "weidmann-at-1-5", "speed", 0.81, "0.81", "m/s", src(WEIDMANN, WEIDMANN_AT_1_5)),
] + [
    {"id": f"seyfried-n60-specific-flow-{key}", "finding": SEYFRIED, "kind": "empirical", "model": WEIDMANN,
     "parameter_sets": ["weidmann-1993"], "scenario": f"seyfried-bottleneck-{key}", "measure": "bottleneck_specific_flow",
     "target": {"value": flow, "stated": stated, "unit": "1/(m*s)", "tier": "verified",
                "source": src(SEYFRIED, SEYFRIED_N60, SEYFRIED_TAG, ARRIVAL_NOTE)}}
    for key, (_, flow, stated) in SEYFRIED_FLOWS.items()
] + [
    {"id": "seyfried-flow-width-slope", "finding": SEYFRIED, "kind": "empirical", "model": WEIDMANN,
     "parameter_sets": ["weidmann-1993"], "scenario": "seyfried-bottleneck-widths", "measure": "bottleneck_flow_per_width",
     "target": {"value": 1.9, "stated": "1.9", "unit": "1/(m*s)", "tier": "verified",
                "source": src(SEYFRIED, "The 1.9 recorded here is the slope of the line labelled \"1.9 b\" in the paper's Figure 9.",
                              "The text does not call it a fit. [verified]", ARRIVAL_NOTE)}},
]

FIXTURES.append({
    "id": "lankershim-discharge-headway", "finding": DISCHARGE, "kind": "empirical", "model": IDM,
    "parameter_sets": ["lankershim-2005-pooled-fit"], "scenario": "lankershim-queue-discharge",
    "measure": "mean_discharge_headway",
    "target": {"value": 2.09, "stated": "2.09", "band": [2.01, 2.19], "unit": "s", "tier": "verified",
               "source": src(DISCHARGE, "From the fourth position on, 318 headways in 106 queues have a mean of",
                             DISCHARGE_TAG, (
                                 "The mean rear-to-rear headway of queued through cars from the fourth position on, "
                                 "about 1,720 cars per lane per hour of green. The same street, morning and half-hour "
                                 "the set was fitted to, so the fixture tests the set against its own street; the "
                                 "finding reads the rate as prevailing, not a base [inference], and it is not a "
                                 "saturation flow for other streets.")),
               "band_source": src(DISCHARGE, "with a 95% bootstrap interval over\n  queues of 2.01–2.19 s", DISCHARGE_TAG,
                                  "The interval is over queues, for the street's mean, not a spread of single headways.")}})

# The set's v0 is a fit value with no speed limit behind it, so no Lankershim fixture tests it.
V0_UNTESTED = (
    "v0 is untested here: the data state no speed limit for the street, and the set's v0 of 19.99 m/s "
    "is a fit value the fit calls loosely pinned. A failure may be the set's v0 or a, not the model.")
POSITION_TAG = "1.85–2.07. [verified]"
POSITION_BAND = src(DISCHARGE, "2.37–3.12, 2.08–2.93, 2.05–2.40\n  and 1.94–2.26 s", "1.94–2.26 s. [verified]",
                    "The interval is over queues, for the street's mean at the position, not a spread of single headways.")
LATER_TAG = "1.83–2.33 s. [verified]"
LATER_BAND = src(DISCHARGE, "1.82–2.12, 1.69–2.03 and 1.83–2.33 s", LATER_TAG,
                 "The interval is over queues, for the street's mean at the position, not a spread of single headways.")
FIXTURES += [
    {"id": f"lankershim-discharge-headway-position-{n}", "finding": DISCHARGE, "kind": "empirical", "model": IDM,
     "parameter_sets": ["lankershim-2005-pooled-fit"], "scenario": "lankershim-queue-discharge",
     "measure": f"mean_headway_position_{n}",
     "target": {"value": value, "stated": f"{value:.2f}", "band": band, "unit": "s", "tier": "verified",
                "source": src(DISCHARGE, span, POSITION_TAG, (
                    f"The mean rear-to-rear headway of the {word} through car in a queue's leading run, "
                    "timed as Agent and Crabtree timed rear wheels over the stop bar.")),
                "band_source": POSITION_BAND}}
    for n, word, value, band, span in [
        (2, "second", 2.68, [2.37, 3.12], "mean headway is 2.68 s (213 queues)"),
        (3, "third", 2.39, [2.08, 2.93], "the third's 2.39"),
        (4, "fourth", 2.21, [2.05, 2.40], "fourth's 2.21"),
        (5, "fifth", 2.09, [1.94, 2.26], "the fifth's 2.09"),
    ]
] + [
    # Decided in .yidam/decisions/engine-pack-units-and-positions.yml; from the ninth on there is no interval.
    {"id": f"lankershim-discharge-headway-position-{n}", "finding": DISCHARGE, "kind": "empirical", "model": IDM,
     "parameter_sets": ["lankershim-2005-pooled-fit"], "scenario": "lankershim-queue-discharge",
     "measure": f"mean_headway_position_{n}",
     "target": {"value": value, "stated": f"{value:.2f}", "band": band, "unit": "s", "tier": "verified",
                "source": src(DISCHARGE, span, LATER_TAG, (
                    f"The mean rear-to-rear headway of the {word} through car in a queue's leading run, over the "
                    f"{queues} of 106 runs that reach it.")),
                "band_source": LATER_BAND}}
    for n, word, value, band, span, queues in [
        (6, "sixth", 1.96, [1.82, 2.12], "the sixth's mean is 1.96 s (45 queues)", 45),
        (7, "seventh", 1.85, [1.69, 2.03], "the seventh's 1.85 (32)", 32),
        (8, "eighth", 2.07, [1.83, 2.33], "eighth's 2.07 (21)", 21),
    ]
] + [{
    "id": "lankershim-discharge-line-speed", "finding": DISCHARGE, "kind": "empirical", "model": IDM,
    "parameter_sets": ["lankershim-2005-pooled-fit"], "scenario": "lankershim-queue-discharge",
    "measure": "median_line_speed",
    "target": {"value": 9.53, "stated": "9.5", "band": [9.31, 9.77], "unit": "m/s", "tier": "verified",
               "source": src(DISCHARGE, "Through cars cross\n  the line at a median 9.5 m/s from the fourth position on",
                             "of 9.31–9.77 m/s. [verified]", (
                                 "The median speed of through cars from the fourth position on as each front crosses "
                                 "the line, the start of the intersection's zone, over positions smoothed ±0.5 s. Cars "
                                 "that stop within 10 s past the line are dropped. The road beyond was mostly clear "
                                 "for the queues' heads, 47 of 106 with no vehicle within 60 m ahead as they crossed, "
                                 "so a scenario with a clear exit matches the street, and a higher speed is not the "
                                 "exit's doing (the finding).")),
               "band_source": src(DISCHARGE, "interval over queues of 9.31–9.77 m/s", "of 9.31–9.77 m/s. [verified]",
                                  "The interval is over queues, for the street's median, not a spread of single cars.")}},
]
for f in FIXTURES:
    if f["id"].startswith("lankershim-discharge-"):
        source = f["target"]["source"]
        source["note"] = f"{source['note']} {V0_UNTESTED}" if source.get("note") else V0_UNTESTED

# MOBIL's on-ramp run, for city-engine's `onramp` kind; .yidam/decisions/engine-pack-mobil-fixture.yml
# and engine-pack-schema-units.yml. Every value is quoted from the finding. Lengths the source states
# in km are written in m, since the schema has no km; nothing else is converted.
MOBIL = "model/mobil-lane-changing.yml"
ONRAMP = "finding/mobil-onramp-lane-changing-rate.yml"
ONRAMP_TAG = "about its type's, and 20% are trucks. [verified]"
ONRAMP_ROAD_TAG = "standing virtual vehicle, and merging vehicles use p = 0.\n    [verified]"
ONRAMP_RUNS_TAG = "and from 7 to 8 km. [verified]"
ONRAMP_PEAKS_TAG = "at about 15 vehicles/km/lane. [verified]"
ONRAMP_SECTION_TAG = "So the stated maxima are the homogeneous section's. [inference]"
ONRAMP_IDM = src(ONRAMP, "IDM with T 1.2 s, a 1.5 m/s², b 2 m/s² and s0 2 m.", ONRAMP_TAG,
                 "The run's IDM values, shared by cars and trucks; chosen for the run, not fitted to traffic.")
ONRAMP_CLASSES = src(ONRAMP, "Cars have v0 120 km/h and a length of\n    4 m, and trucks v0 80 km/h and 12 m.", ONRAMP_TAG)
ONRAMP_RAMP = src(ONRAMP, "The on-ramp at 7.5 km has a 300 m merging lane that ends in a", ONRAMP_ROAD_TAG, (
    "The merge lane begins at the ramp, on the kerb side, and ends in a standing virtual vehicle; merging "
    "vehicles use p = 0. Whether a merge counts as a lane change is not stated, which matters only on the "
    "7–8 km section, not on the measured one."))
ONRAMP_INFLOWS = "Figure 3 pools runs with upstream inflows from 100 to\n  1,800 vehicles/h/lane"
ONRAMP_CELLS = src(ONRAMP, "The road is cut into cells of 1 km and 1 min.", "the rate is n/(∆x∆t). [verified]",
                   "Stated as 1 km and 1 min.")
ONRAMP_SECTION = src(ONRAMP, "the 5–6 km curve", ONRAMP_SECTION_TAG, (
    "Stated as one of the two sections Figure 3 is measured on, 5–6 km and 7–8 km; that the stated peaks "
    "are this section's is read from the figure. Stated in km, written here in m."))
ONRAMP_IN_M = "Stated in km; written here in m, since the schema has no km."


def onramp_scenario(key, p, span):
    return {"id": f"mobil-onramp-{key}", "kind": "onramp", "parameters": [
        par("road_length", 10000, "m", "verified", src(ONRAMP, "Two lanes,\n    10 km, open boundaries.", ONRAMP_ROAD_TAG,
                                                        ONRAMP_IN_M)),
        par("ramp_position", 7500, "m", "verified", dict(ONRAMP_RAMP, note=f"{ONRAMP_RAMP['note']} {ONRAMP_IN_M}")),
        par("merge_length", 300, "m", "verified", ONRAMP_RAMP),
        par("inflow_min", 100, "veh/h", "verified", src(ONRAMP, ONRAMP_INFLOWS, ONRAMP_RUNS_TAG, (
            "Per main lane, not for the road. The runs Figure 3 pools sweep the upstream inflow from this "
            "value; the step between runs is not stated."))),
        par("inflow_max", 1800, "veh/h", "verified", src(ONRAMP, ONRAMP_INFLOWS, ONRAMP_RUNS_TAG, (
            "Per main lane, not for the road. The highest inflow of the runs Figure 3 pools."))),
        par("ramp_inflow", 500, "veh/h", "verified", src(
            ONRAMP, "a constant ramp flow of 500 vehicles/h", ONRAMP_RUNS_TAG,
            "The ramp in all, which has one lane; held constant in every run of the sweep.")),
        par("politeness", p, "1", "verified", src(ONRAMP, span, ONRAMP_PEAKS_TAG, (
            "MOBIL's p for every vehicle on the main road; merging vehicles use p = 0 whatever this is."))),
        par("time_step", 0.25, "s", "verified", src(ONRAMP, "0.25 s update. [verified]", note=(
            "An explicit update; the source does not say which. It reports 0.25, 0.1 and 0.01 s giving "
            "only a marginal difference in the rates."))),
        par("section_start", 5000, "m", "inference", ONRAMP_SECTION),
        par("section_end", 6000, "m", "inference", ONRAMP_SECTION),
        par("cell_length", 1000, "m", "verified", dict(ONRAMP_CELLS, note=f"{ONRAMP_CELLS['note']} {ONRAMP_IN_M}")),
        par("cell_duration", 1, "min", "verified", ONRAMP_CELLS),
        par("time_headway", 1.2, "s", "verified", ONRAMP_IDM, "T"),
        par("max_acceleration", 1.5, "m/s^2", "verified", ONRAMP_IDM, "a"),
        par("comfortable_deceleration", 2, "m/s^2", "verified", ONRAMP_IDM, "b"),
        par("jam_distance", 2, "m", "verified", ONRAMP_IDM, "s0"),
        par("acceleration_exponent", 4, "1", "verified", src(
            ONRAMP, "δ is 4, written into the IDM's equation", "rather than listed with the other values. [verified]",
            "Eq. 8 writes the free-road term as a[1 − (v/v0)⁴]."), "δ"),
        par("jam_distance_sqrt_term", 0, "m", "inference", src(ONRAMP, "s1 is 0. [inference]", note=(
            "Eq. 9 writes the desired gap as s0 + vT + v∆v/(2√(ab)), with no s1 term. It writes no floor "
            "on the gap either, and whether the authors' code floored it is not stated.")), "s1"),
        par("car_v0", 120, "km/h", "verified", ONRAMP_CLASSES),
        par("truck_v0", 80, "km/h", "verified", ONRAMP_CLASSES),
        par("v0_spread", 0.2, "1", "verified", src(
            ONRAMP, "Each vehicle's v0 is uniformly distributed ±20%", ONRAMP_TAG,
            "±20% about its class's v0, read as a uniform draw of the class's v0 times 1 ± 0.2.")),
        par("car_length", 4, "m", "verified", ONRAMP_CLASSES),
        par("truck_length", 12, "m", "verified", ONRAMP_CLASSES),
        par("truck_share", 0.2, "1", "verified", src(ONRAMP, "and 20% are trucks. [verified]")),
    ]}


ONRAMP_COUNT = (
    "Lane changes per hour and kilometre of road, both lanes counted together, not per lane; density is per "
    "kilometre and lane. Each 1 km × 1 min cell's rate is n/(∆x∆t), and the rates are averaged over cells in "
    "the same density interval, whose width is not stated (the markers suggest about 2 vehicles/km/lane, "
    "[inference]). The peak is the 5–6 km section's, under symmetric rules. A reference-implementation "
    "target: the authors' own simulation, not observed drivers. Whether the authors' code floored the IDM's "
    "desired gap is not stated.")
SCENARIOS += [onramp_scenario("p0", 0, "\"about 1100/h/km\" at p = 0"),
              onramp_scenario("p1", 1, "\"only 600\" at p = 1")]
FIXTURES += [
    {"id": f"mobil-onramp-peak-rate-{key}", "finding": ONRAMP, "kind": "reference-implementation", "model": MOBIL,
     "parameter_sets": ["kesting-treiber-helbing-2007"], "scenario": f"mobil-onramp-{key}",
     "measure": "peak_lane_change_rate",
     "target": {"value": value, "stated": stated, "band": band, "unit": "1/(h*km)", "tier": "inference",
                "source": src(ONRAMP, span, ONRAMP_SECTION_TAG, ONRAMP_COUNT),
                "band_source": src(ONRAMP, band_span, "lie inside both. [inference]", (
                    "The stated figure read as rounded to the nearest hundred; the 5–6 km curve's plotted "
                    "peak lies inside the band."))}}
    for key, value, stated, band, span, band_span in [
        ("p0", 1100, "1100", [1050, 1150], "\"about 1100/h/km\" at p = 0", "\"about 1100\" spans 1,050–1,150"),
        ("p1", 600, "600", [550, 650], "\"only 600\" at p = 1", "\"600\" spans 550–650"),
    ]
]

EFFECTS = [
    {"id": "crowding-slows-walking", "cause": "performance-measure/pedestrian-density.yml",
     "mechanism": "mechanism/density-limits-walking-speed.yml", "measure": "human-factor/walking-speed.yml",
     "sign": "decrease",
     "magnitude": {"value": -0.4, "unit": "1", "relative": True,
                   "basis": "Weidmann's formula at 1.5 P/m², against free speed"},
     "tier": "inference", "source": src(WEIDMANN, WEIDMANN_AT_1_5)},
]

# ── the graph ─────────────────────────────────────────────────────────────────


def unescape(s):
    return re.sub(r"\\(.)", lambda m: {"t": "\t", "n": "\n", "r": "\r"}.get(m.group(1), m.group(1)), s)


def read_graph():
    path = os.environ.get("YIDAM_GRAPH")
    if not path:
        raise SystemExit("engine-pack: $YIDAM_GRAPH not set; the step's reads must admit the corpus nodes")
    nodes = {}
    with open(path, encoding="utf-8") as fh:
        for line in fh:
            if line.startswith("#"):
                continue
            f = [unescape(x) for x in line.rstrip("\n").split("\t")]
            if f[0] == "node":
                nodes[short(f[1])] = {"class": f[2], "label": f[3], "props": {}, "links": []}
            elif f[0] == "prop":
                kind, raw = f[3], f[4]
                value = int(raw) if kind == "int" else float(raw) if kind == "float" else raw
                nodes[short(f[1])]["props"][f[2]] = value
            elif f[0] == "link":
                nodes[short(f[1])]["links"].append((f[3], f[4], f[5], f[6] == "true"))
    return nodes


def short(path):
    return path[len(CORPUS):] if path.startswith(CORPUS) else path


_bodies = {}


def body(node):
    if node not in _bodies:
        with open(CORPUS + node, "rb") as fh:
            _bodies[node] = fh.read()
    return _bodies[node]


# ── span checking, as city-engine's check-spans does it ───────────────────────


def positions(haystack, needle):
    out, i = [], haystack.find(needle)
    while i >= 0:
        out.append(i)
        i = haystack.find(needle, i + 1)
    return out


def span_problem(source, tier):
    """None if the source holds; else what is wrong. `tier` None means either tag will do."""
    try:
        text = body(source["node"])
    except FileNotFoundError:
        return f"{source['node']} is not in the input tree"
    span = source["span"]
    governing = source.get("tier_span", span)
    if "[open]" in span or "[open]" in governing:
        return "a span carries [open]"
    at = positions(text, span.encode())
    if not at:
        return f"span not verbatim: {span!r}"
    gov = positions(text, governing.encode())
    if not gov:
        return f"tier_span not verbatim: {governing!r}"
    if not any(abs(s - g) <= REACH for s in at for g in gov):
        return f"tier_span more than {REACH} bytes from its span: {governing!r}"
    tags = [f"[{tier}]"] if tier else ["[verified]", "[inference]"]
    if not any(t in governing for t in tags):
        return f"governing text carries no {' or '.join(tags)}: {governing!r}"
    return None


def cited(pack):
    for m in pack["models"]:
        yield f"{m['node']} formulation", m["formulation"], None
        for s in m["parameter_sets"]:
            for p in s["parameters"]:
                yield from cited_param(f"{m['node']}#{s['id']}/{p['name']}", p)
    for s in pack["scenarios"]:
        for p in s["parameters"]:
            yield from cited_param(f"scenario/{s['id']}/{p['name']}", p)
    for e in pack["effects"]:
        yield f"effect/{e['id']}", e["source"], e["tier"]
    for f in pack["fixtures"]:
        t = f["target"]
        yield f"fixture/{f['id']}/target", t["source"], t["tier"]
        if "band_source" in t:
            yield f"fixture/{f['id']}/band", t["band_source"], t["tier"]
        if "source" in f.get("tolerance", {}):
            yield f"fixture/{f['id']}/tolerance", f["tolerance"]["source"], None


def cited_param(location, p):
    yield location, p["source"], p["tier"]
    if "valid_range" in p:
        yield location + "/valid_range", p["valid_range"]["source"], p["valid_range"]["tier"]


# ── generated: models and parameter sets ──────────────────────────────────────


def raw_line(text, prop):
    """The `prop: value` line of a node's properties block, as the file writes it."""
    m = re.search(rb"^  " + prop.encode() + rb": .*$", text, re.M)
    return m


def value_span(text, props):
    """The verbatim properties text from the first to the last of `props`."""
    found = [raw_line(text, p) for p in props]
    if not all(found):
        return None
    start = min(m.start() for m in found)
    end = max(m.end() for m in found)
    return text[start:end].decode().strip()


def tag_span(text, tier, span):
    """The first line carrying [tier] within reach of the span, cut through the tag. The first,
    because a parameter node's description opens with the sentence that states the value."""
    tag = f"[{tier}]".encode()
    anchor = text.find(span.encode())
    for i in positions(text, tag):
        line_start = text.rfind(b"\n", 0, i) + 1
        cut = text[line_start:i + len(tag)].decode().strip()
        if len(cut) >= 3 and abs(text.find(cut.encode()) - anchor) <= REACH:
            return cut
    return None


def catalog_stem(links):
    for rel, raw, _, _ in links:
        if rel == "cites" and "/catalog/" in raw:
            return os.path.splitext(os.path.basename(raw))[0]
    return None


def set_id_from_catalog(stem):
    """A catalog stem through its year — `weidmann-1993-transporttechnik-…` → `weidmann-1993`."""
    m = re.match(r"^(.*?-(?:19|20)\d\d[a-z]?)(?:-|$)", stem)
    return m.group(1) if m else stem


def slug(text):
    """`Table I` → `table-i`; the signs kept, so `e = +0.02` and `e = −0.02` stay apart."""
    text = text.replace("+", " plus ").replace("−", " minus ")
    return re.sub(r"[^a-z0-9]+", "-", text.lower()).strip("-")


def parameter(path, node):
    """(model, set key, set label, entry) or (None, reason)."""
    props, links = node["props"], node["links"]
    models = [short(resolved) for rel, _, resolved, ok in links if rel == "parameter-of" and ok]
    if len(models) != 1:
        return None, f"parameter-of resolves to {len(models)} models"
    model = models[0]
    tier = props.get("standing")
    if tier not in ("verified", "inference"):
        return None, f"standing is {tier or 'unstated'}"
    unit = UNITS.get(props.get("unit"))
    if unit is None:
        return None, f"unit {props.get('unit')!r} has no engine unit"
    stem = os.path.splitext(os.path.basename(path))[0]
    model_stem = os.path.splitext(os.path.basename(model))[0]
    name = stem[len(model_stem) + 1:] if stem.startswith(model_stem + "-") else stem
    year = re.search(r"-((?:19|20)\d\d)$", name)
    if year and year.group(1) in str(props.get("parameter_set", "")):
        name = name[:year.start()]  # `tau-2000` in the `2000 body-force` set is its `tau`
    name = NAMES.get(path) or name.replace("-", "_")
    if not re.fullmatch(r"[a-z][a-z0-9_]*", name):
        return None, f"name {name!r} does not fit the schema's pattern"

    dist = props.get("distribution")
    entry = {"name": name, "symbol": props["symbol"]} if "symbol" in props else {"name": name}
    text = body(path)
    if dist == "point" and "value" in props:
        entry["value"] = props["value"]
        span = value_span(text, ["value"])
    elif dist == "normal" and "value" in props and "spread" in props:
        entry["distribution"] = {"kind": "normal", "mean": props["value"], "sd": props["spread"]}
        span = value_span(text, ["value", "spread"])
    elif dist == "uniform" and "lower" in props and "upper" in props:
        entry["distribution"] = {"kind": "uniform", "min": props["lower"], "max": props["upper"]}
        span = value_span(text, ["lower", "upper"])
    elif dist == "swept" and "value" in props and "lower" in props and "upper" in props:
        entry["value"] = props["value"]
        span = value_span(text, ["value"])
    elif dist == "observed-range":
        # A range seen is not a uniform draw; city-engine decides whether to add a range kind.
        return None, "observed range, no distribution stated"
    elif dist == "skewed":
        # The pack schema has no skewed kind, and a range passed as uniform would misstate the draw.
        return None, "skewed draw, no such kind in the engine's schema"
    else:
        return None, f"distribution {dist} without the values the schema needs for it"
    if span is None:
        return None, "its values are not on lines of their own"
    governing = tag_span(text, tier, span)
    if governing is None:
        return None, f"no [{tier}] within {REACH} bytes of its value"
    entry.update({"unit": unit, "tier": tier, "source": src(path, span, governing)})
    if dist == "swept":
        range_span = value_span(text, ["lower", "upper"])
        entry["valid_range"] = {"min": props["lower"], "max": props["upper"], "tier": tier,
                                "source": src(path, range_span, tag_span(text, tier, range_span),
                                              "The range the authors swept in simulation, not a calibration.")}
    problem = span_problem(entry["source"], tier)
    if problem is None and "valid_range" in entry:
        problem = span_problem(entry["valid_range"]["source"], tier)
    if problem:
        return None, problem

    named = props.get("parameter_set")
    stem_c = catalog_stem(links)
    if named:
        key, label = slug(named), f"{named} ({stem_c})" if stem_c else named
    elif stem_c:
        key, label = set_id_from_catalog(stem_c), stem_c
    else:
        return None, "no parameter_set and no cited catalog entry to name its set"
    return (model, key, label, named is not None, entry), None


def formulation(model, node):
    text = body(model)
    lines = [l.strip() for l in node["props"].get("formulation", "").splitlines() if l.strip()]
    if not lines:
        return None, "no formulation"
    # The first line, governed by the first tag near it; failing that, the first tagged line,
    # which carries its own tag.
    first = lines[0].split("[open]")[0].strip()
    tagged = []
    for l in lines:
        hits = [l.index(t) + len(t) for t in ("[verified]", "[inference]") if t in l]
        if hits and "[open]" not in l[:min(hits)]:
            tagged.append(l[:min(hits)])
    for cut in tagged:
        s = src(model, first, None if cut == first else cut)
        if span_problem(s, None) is None:
            return s, None
    if tagged and span_problem(src(model, tagged[0]), None) is None:
        return src(model, tagged[0]), None
    return None, "no formulation line carries [verified] or [inference]"


def models(graph, omitted):
    sets = {}  # model → key → {"label", "named", "params": {name: (path, entry)}}
    loose = {}  # model → [(path, entry)] from parameters with no parameter_set
    for path in sorted(p for p, n in graph.items() if n["class"] == "parameter"):
        result, reason = parameter(path, graph[path])
        if result is None:
            omitted["parameters"].append({"node": path, "reason": reason})
            continue
        model, key, label, named, entry = result
        s = sets.setdefault(model, {}).setdefault(key, {"label": label, "named": named, "params": {}})
        if entry["name"] in s["params"]:
            omitted["parameters"].append({"node": path, "reason": f"set {key} already has {entry['name']}"})
            continue
        s["params"][entry["name"]] = (path, entry)
        if not named:
            loose.setdefault(model, []).append((key, path, entry))

    # A parameter with no parameter_set, in a model that has named sets, is common to them.
    for model, items in loose.items():
        named_keys = [k for k, s in sets[model].items() if s["named"]]
        if not named_keys:
            continue
        for key, path, entry in items:
            del sets[model][key]["params"][entry["name"]]
            for k in named_keys:
                if entry["name"] in sets[model][k]["params"]:
                    omitted["parameters"].append({"node": path, "reason": f"set {k} already has {entry['name']}"})
                else:
                    sets[model][k]["params"][entry["name"]] = (path, entry)
        for key in [k for k, s in sets[model].items() if not s["params"]]:
            del sets[model][key]

    # Every model node is either exported or listed, with the reason.
    params_of = {}
    for path, n in graph.items():
        if n["class"] == "parameter":
            for rel, _, resolved, ok in n["links"]:
                if rel == "parameter-of" and ok:
                    params_of.setdefault(short(resolved), []).append(path)
    out = []
    every = {p for p, n in graph.items() if n["class"] == "model"}
    for model in sorted(every | set(sets) | set(CURATED_SETS)):
        if model in every and model not in sets and model not in CURATED_SETS:
            n = len(params_of.get(model, []))
            omitted["models"].append({"node": model, "reason": (
                f"no parameter set: all {n} of its parameter nodes are omitted (see omitted_parameters)" if n else
                "no parameter set: no parameter node is a parameter-of it, and none is curated")})
            continue
        node = graph.get(model)
        if node is None:
            omitted["models"].append({"node": model, "reason": "not in the input tree"})
            continue
        fidelity = FIDELITY.get(node["props"].get("model_family"))
        if fidelity is None:
            omitted["models"].append({"node": model, "reason": f"model_family {node['props'].get('model_family')!r} has no fidelity"})
            continue
        form, reason = formulation(model, node)
        if form is None:
            omitted["models"].append({"node": model, "reason": reason})
            continue
        parameter_sets = []
        for key, s in sets.get(model, {}).items():
            ps = {"id": key, "label": s["label"]}
            notes = sorted({UNIT_CONTEXT[u] for u in (graph[p]["props"].get("unit") for p, _ in s["params"].values())
                            if u in UNIT_CONTEXT})
            if notes:
                ps["context"] = " ".join(notes)
            ps["parameters"] = [e for _, e in s["params"].values()]
            parameter_sets.append(ps)
        parameter_sets += CURATED_SETS.get(model, [])
        out.append({"node": model, "label": node["label"], "fidelity": fidelity, "formulation": form,
                    "parameter_sets": parameter_sets})
    return out


# ── assembling and checking ───────────────────────────────────────────────────


def check(pack, graph):
    problems = []
    for location, source, tier in cited(pack):
        problem = span_problem(source, tier)
        if problem:
            problems.append(f"{location} ({source['node']}): {problem}")
    named = {m["node"] for m in pack["models"]}
    for e in pack["effects"]:
        named |= {e["cause"], e["mechanism"], e["measure"], e["source"]["node"]}
    for f in pack["fixtures"]:
        named |= {f["finding"], f["model"]}
    problems += [f"{n}: not a node in the input tree" for n in sorted(named) if n not in graph]
    sets = {m["node"]: {s["id"] for s in m["parameter_sets"]} for m in pack["models"]}
    scenarios = {s["id"] for s in pack["scenarios"]}
    for f in pack["fixtures"]:
        if f["model"] not in sets:
            problems.append(f"fixture {f['id']}: model {f['model']} is not in the pack")
        for s in f["parameter_sets"]:
            if s not in sets.get(f["model"], set()):
                problems.append(f"fixture {f['id']}: {f['model']} has no parameter set {s}")
        if f["scenario"] not in scenarios:
            problems.append(f"fixture {f['id']}: scenario {f['scenario']} is not in the pack")
    ids = [f["id"] for f in pack["fixtures"]]
    problems += [f"fixture id {i} appears twice" for i in sorted(set(ids)) if ids.count(i) > 1]
    for m in pack["models"]:
        for s in m["parameter_sets"]:
            if not re.fullmatch(r"[a-z0-9][a-z0-9-]*", s["id"]):
                problems.append(f"{m['node']}: set id {s['id']!r} does not fit the schema's pattern")
            names = [p["name"] for p in s["parameters"]]
            problems += [f"{m['node']}#{s['id']}: {n} appears twice" for n in sorted(set(names)) if names.count(n) > 1]
            for p in s["parameters"]:
                r = p.get("valid_range")
                if r and "value" in p and not r["min"] <= p["value"] <= r["max"]:
                    problems.append(f"{m['node']}#{s['id']}/{p['name']}: value outside its valid range")
        ids = [s["id"] for s in m["parameter_sets"]]
        problems += [f"{m['node']}: set {i} appears twice" for i in sorted(set(ids)) if ids.count(i) > 1]
    return problems


def yaml_str(s):
    return '"' + s.replace("\\", "\\\\").replace('"', '\\"') + '"'


def main():
    graph = read_graph()
    commit = os.environ.get("YIDAM_INPUT_COMMIT", "")
    if not re.fullmatch(r"[0-9a-f]{40}", commit):
        raise SystemExit("engine-pack: $YIDAM_INPUT_COMMIT is not a commit; run this step with `yidam run`")
    omitted = {"parameters": [], "models": []}
    pack = {
        "pack_format": 1,
        "corpus": "traffic-design",
        "corpus_commit": commit,
        "produced_by": {
            "kind": "capability",
            "name": "traffic-design/.yidam/capabilities/engine-pack.py",
            "note": (
                "Models and parameter sets are generated from the parameter class; scenarios, fixtures, "
                "effects and the IDM ring-refit and Lankershim sets are curated in the capability. Every span "
                "is checked against the corpus at corpus_commit before the pack is written. Omissions are listed in "
                ".yidam/computed/engine-pack-omissions.yml."
            ),
        },
        "models": models(graph, omitted),
        "effects": EFFECTS,
        "scenarios": SCENARIOS,
        "fixtures": FIXTURES,
    }
    problems = check(pack, graph)
    if problems:
        raise SystemExit("engine-pack: refusing to write a pack whose sources do not hold:\n  " + "\n  ".join(problems))

    out = os.path.join(os.environ["YIDAM_OUT"], ".yidam", "computed")
    os.makedirs(out, exist_ok=True)
    with open(os.path.join(out, "engine-pack.json"), "w", encoding="utf-8") as fh:
        json.dump(pack, fh, ensure_ascii=False, indent=2)
        fh.write("\n")

    n_params = sum(len(s["parameters"]) for m in pack["models"] for s in m["parameter_sets"])
    lines = [
        "# What engine-pack left out of .yidam/computed/engine-pack.json, and why. Written by",
        "# .yidam/capabilities/engine-pack.py; see .yidam/decisions/engine-pack.yml. The input",
        "# commit is in the run's receipt, not here: .yidam/decisions/engine-pack-corpus-commit.yml.",
        "exported:",
        f"  models: {len(pack['models'])}",
        f"  parameter_sets: {sum(len(m['parameter_sets']) for m in pack['models'])}",
        f"  parameters: {n_params}",
        f"  scenarios: {len(pack['scenarios'])}",
        f"  fixtures: {len(pack['fixtures'])}",
        f"  effects: {len(pack['effects'])}",
        "models:",
    ]
    lines += [f"  - model: {m['node']}\n    sets: [{', '.join(s['id'] for s in m['parameter_sets'])}]"
              for m in pack["models"]]
    for kind in ("models", "parameters"):
        lines.append(f"omitted_{kind}:" + ("" if omitted[kind] else " []"))
        lines += [f"  - node: {o['node']}\n    reason: {yaml_str(o['reason'])}" for o in omitted[kind]]
    lines.append("omitted_fixtures:" + ("" if OMITTED_FIXTURES else " []"))
    lines += [f"  - fixture: {o['fixture']}\n    reason: {yaml_str(o['reason'])}" for o in OMITTED_FIXTURES]
    with open(os.path.join(out, "engine-pack-omissions.yml"), "w", encoding="utf-8") as fh:
        fh.write("\n".join(lines) + "\n")


if __name__ == "__main__":
    main()
