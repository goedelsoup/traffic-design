"""cmf-clearinghouse: the corpus's stated crash modification factors, checked against the FHWA CMF Clearinghouse.

Connector for the FHWA Crash Modification Factors Clearinghouse (cmfclearinghouse.fhwa.dot.gov),
which publishes its whole database as one CSV. For each CMF and standard error a finding states,
it finds the record the finding's study gave the Clearinghouse and checks the two agree within
the rounding of the stated figure. Where the corpus records how a study was done, it checks the
record's method coding. It also counts the whole database by star rating and by jurisdiction.
Writes $YIDAM_OUT/.yidam/computed/cmf-clearinghouse.yml. Standard library only.

Offline by default. `yidam run` invokes it against the committed fixture: every record of the
download, projected to COLUMNS and gzipped without a timestamp, with source.json naming the full
file by sha256. `--fetch` downloads the CSV again and rewrites both, for a person to commit as a
`refresh:`; it is never run by `yidam run`.
"""

import csv
import datetime
import gzip
import hashlib
import io
import json
import os
import re
import subprocess
import sys
from collections import Counter

FIXTURE = ".yidam/capabilities/fixtures/cmf-clearinghouse"
PROJECTION = "cmfclearinghouse-projection.csv.gz"
PAGE_URL = "https://cmfclearinghouse.fhwa.dot.gov/cmf_data.php"
SOURCE_URL = "https://cmfclearinghouse.fhwa.dot.gov/cmf_datacsv.php?file=cmfclearinghouse.csv"
DICTIONARY_URL = "https://cmfclearinghouse.fhwa.dot.gov/cmf_datapdf.php?file=cmfdictionary.pdf"

# The columns kept from the download. Meanings are from the Clearinghouse data dictionary
# (v. September 2022): crfactor is the crash reduction factor in whole percent, accModFactor
# the CMF, the two StanErrorCrf fields its standard error in percent (adjusted by the HSM 1st
# Edition authors, or not), qualRating the star rating (−2, −3, −4: cannot be rated), and bai_14
# "Possible bias due to RTM is addressed or the treatment was a systemwide implementation?".
COLUMNS = (
    "crfid", "studyid", "cmid", "cmName", "catname", "subcatname", "priorCondition",
    "qualRating", "accModFactor", "crfactor", "adjStanErrorCrf", "unAdjStanErrorCrf",
    "inFirstHSM", "typeMethodText", "bai_14", "crashType", "crashSeverityKABCO", "areaType",
    "minNumLanes", "maxNumLanes", "state", "municipality", "country", "pubYear", "title",
    "authors",
)

# (node, crfid, what the node states, stated CMF, stated standard error or None). Stated
# figures are strings so the tolerance follows their rounding. Matching a finding to a record is
# a judgement made here, once, by an author.
F = "finding/"
CMF_CHECKS = (
    (F + "fayish-gross-2010-lpi-crash-reduction", "1993", "LPI, pedestrian–vehicle crashes", "0.41", "0.064"),
    (F + "hrt-18-044-lpi-crash-reduction", "9918", "LPI, vehicle–pedestrian crashes, all three cities", "0.87", "0.05"),
    (F + "hrt-18-044-lpi-crash-reduction", "9903", "LPI, Chicago", "0.81", "0.070"),
    (F + "hrt-18-044-lpi-crash-reduction", "9912", "LPI, New York City", "0.91", "0.062"),
    (F + "hrt-18-044-lpi-crash-reduction", "9915", "LPI, Charlotte", "0.54", "0.38"),
    (F + "nchrp-841-advance-yield-line-crashes", "9017", "advance YIELD or STOP markings, pedestrian crashes, recommended", "0.750", "0.230"),
    (F + "nchrp-841-phb-pedestrian-crashes", "9020", "PHB alone, pedestrian crashes, recommended", "0.453", None),
    (F + "nchrp-841-phb-pedestrian-crashes", "9022", "PHB with advance markings, total crashes", "0.820", None),
    (F + "nchrp-841-phb-pedestrian-crashes", "9023", "PHB with advance markings, rear-end and sideswipe", "0.876", None),
    (F + "nchrp-841-refuge-island-crashes", "8799", "refuge island, pedestrian crashes, recommended", "0.685", "0.183"),
    (F + "nchrp-841-rrfb-pedestrian-crashes", "9024", "RRFB, pedestrian crashes", "0.526", "0.377"),
    (F + "nchrp-1043-signal-to-roundabout-cmf", "225", "all settings, HSM, all crashes", "0.52", None),
    (F + "nchrp-1043-signal-to-roundabout-cmf", "226", "all settings, HSM, injury", "0.22", None),
    (F + "nchrp-1043-signal-to-roundabout-cmf", "222", "urban, HSM, all crashes", "0.99", None),
    (F + "nchrp-1043-signal-to-roundabout-cmf", "223", "urban, HSM, injury", "0.40", None),
    (F + "nchrp-1043-signal-to-roundabout-cmf", "224", "two-lane, suburban, HSM, all crashes", "0.33", None),
    (F + "nchrp-1043-signal-to-roundabout-cmf", "4184", "all settings, Gross et al., all crashes", "0.79", None),
    (F + "nchrp-1043-signal-to-roundabout-cmf", "4185", "all settings, Gross et al., injury", "0.34", None),
    (F + "nchrp-1043-signal-to-roundabout-cmf", "4188", "urban, Gross et al., all crashes", "1.15", None),
    (F + "nchrp-1043-signal-to-roundabout-cmf", "4189", "urban, Gross et al., injury", "0.45", None),
    (F + "nchrp-1043-signal-to-roundabout-cmf", "4186", "suburban, Gross et al., all crashes", "0.58", None),
    (F + "nchrp-1043-signal-to-roundabout-cmf", "4187", "suburban, Gross et al., injury", "0.26", None),
    (F + "nchrp-1043-signal-to-roundabout-cmf", "4192", "4-approach, Gross et al., all crashes", "0.76", None),
    (F + "nchrp-1043-signal-to-roundabout-cmf", "4193", "4-approach, Gross et al., injury", "0.34", None),
    (F + "nchrp-1043-signal-to-roundabout-cmf", "4190", "3-approach, Gross et al., all crashes", "1.07", None),
    (F + "nchrp-1043-signal-to-roundabout-cmf", "4191", "3-approach, Gross et al., injury", "0.37", None),
    (F + "nchrp-1043-signal-to-roundabout-cmf", "4196", "single-lane only, Gross et al., all crashes", "0.74", None),
    (F + "nchrp-1043-signal-to-roundabout-cmf", "4197", "single-lane only, Gross et al., injury", "0.45", None),
    (F + "nchrp-1043-twsc-to-roundabout-cmf", "227", "single- or two-lane, all settings, all crashes", "0.56", None),
    (F + "nchrp-1043-twsc-to-roundabout-cmf", "228", "single- or two-lane, all settings, injury", "0.18", None),
    (F + "nchrp-1043-twsc-to-roundabout-cmf", "229", "single-lane, rural, all crashes", "0.29", None),
    (F + "nchrp-1043-twsc-to-roundabout-cmf", "230", "single-lane, rural, injury", "0.13", None),
    (F + "nchrp-1043-twsc-to-roundabout-cmf", "238", "single-lane, suburban, all crashes", "0.22", None),
    (F + "nchrp-1043-twsc-to-roundabout-cmf", "239", "single-lane, suburban, injury", "0.22", None),
    (F + "nchrp-1043-twsc-to-roundabout-cmf", "233", "single-lane, urban, all crashes", "0.61", None),
    (F + "nchrp-1043-twsc-to-roundabout-cmf", "234", "single-lane, urban, injury", "0.22", None),
    (F + "nchrp-1043-twsc-to-roundabout-cmf", "240", "two-lane, suburban, all crashes", "0.81", None),
    (F + "nchrp-1043-twsc-to-roundabout-cmf", "241", "two-lane, suburban, injury", "0.32", None),
    (F + "nchrp-1043-twsc-to-roundabout-cmf", "235", "two-lane, urban, all crashes", "0.88", None),
    (F + "nchrp-1043-awsc-to-roundabout-cmf", "242", "all settings, all crashes (NCHRP 572 index and SE)", "1.03", "0.146"),
)

# (node, crfid, the method the node records, a phrase whose presence in the record's method
# coding contradicts it).
METHOD_CHECKS = (
    (F + "fayish-gross-2010-lpi-crash-reduction", "1993",
     "before–after with comparison groups; EB attempted but no SPF calibrated, and the comparison "
     "group cannot account for regression to the mean",
     "empirical bayes"),
)

NODES = tuple(sorted({c[0] for c in CMF_CHECKS} | {c[0] for c in METHOD_CHECKS}))
US_NODE = "jurisdiction/united-states"

US_NAMES = {"usa", "u.s.a.", "united states", "us", "u.s.", "united states of america"}
COUNTRY_ALIASES = {"uk": "United Kingdom", "england": "United Kingdom", "korea": "South Korea"}
US_STATES = re.compile(r"[A-Z]{2}(\s*,\s*[A-Z]{2})*")
MISSING = ("", "\\N")


def download(url):
    """The server sends its leaf certificate without the Entrust intermediate, which Python's
    ssl cannot complete and macOS curl can, so the download goes through curl, still verified."""
    return subprocess.run(["curl", "-sSfL", "--max-time", "600", url], check=True,
                          capture_output=True).stdout


def last_update():
    page = download(PAGE_URL).decode("utf-8", "replace")
    found = re.search(r"Last Update:(?:&nbsp;|\s)*([A-Z][a-z]+ \d{1,2}, \d{4})", page)
    return found.group(1) if found else None


def fetch():
    body = download(SOURCE_URL)
    rows = list(csv.DictReader(io.StringIO(body.decode("utf-8-sig"))))
    buf = io.StringIO()
    writer = csv.writer(buf, lineterminator="\n")
    writer.writerow(COLUMNS)
    for row in rows:
        writer.writerow([row[c] for c in COLUMNS])
    os.makedirs(FIXTURE, exist_ok=True)
    with open(os.path.join(FIXTURE, PROJECTION), "wb") as fh:
        fh.write(gzip.compress(buf.getvalue().encode("utf-8"), mtime=0))
    meta = {
        "url": SOURCE_URL,
        "dictionary": DICTIONARY_URL,
        "bytes": len(body),
        "sha256": hashlib.sha256(body).hexdigest(),
        "records": len(rows),
        "columns_kept": list(COLUMNS),
        "page_last_update": last_update(),
        "retrieved": datetime.date.today().isoformat(),
    }
    with open(os.path.join(FIXTURE, "source.json"), "w", encoding="utf-8") as fh:
        json.dump(meta, fh, indent=2)
        fh.write("\n")
    print(f"{len(rows)} records, {len(body)} bytes, sha256 {meta['sha256']}")


def sha256(path):
    with open(path, "rb") as fh:
        return hashlib.sha256(fh.read()).hexdigest()


def load():
    with open(os.path.join(FIXTURE, "source.json"), encoding="utf-8") as fh:
        meta = json.load(fh)
    with gzip.open(os.path.join(FIXTURE, PROJECTION), "rt", encoding="utf-8") as fh:
        rows = list(csv.DictReader(fh))
    if len(rows) != meta["records"]:
        raise SystemExit(f"cmf-clearinghouse: projection has {len(rows)} records, source.json says {meta['records']}")
    return meta, {r["crfid"]: r for r in rows}


def num(value):
    return None if value in MISSING else float(value)


def tolerance(stated):
    decimals = len(stated.split(".")[1]) if "." in stated else 0
    return round(0.5 * 10 ** -decimals, decimals + 1)


def jurisdiction(row):
    country = row["country"].strip()
    if country.lower() in US_NAMES:
        return "United States (country field)"
    if country not in MISSING:
        if "usa" in country.lower():
            return "United States with another country"
        return COUNTRY_ALIASES.get(country.lower(), country)
    if US_STATES.fullmatch(row["state"].strip()):
        return "United States (state field only)"
    return "not stated"


def cmf_checks(records):
    out = []
    for node, crfid, what, stated, stated_se in CMF_CHECKS:
        r = records[crfid]
        cmf = num(r["accModFactor"])
        tol = tolerance(stated)
        row = {
            "node": node,
            "crfid": int(crfid),
            "claim": what,
            "stated": float(stated),
            "record_cmf": cmf,
            "tolerance": tol,
            "agrees": cmf is not None and abs(cmf - float(stated)) <= tol + 1e-9,
        }
        se = num(r["unAdjStanErrorCrf"])
        adj = num(r["adjStanErrorCrf"])
        row["record_se"] = None if se is None else round(se / 100, 4)
        if adj is not None:
            row["record_se_hsm_adjusted"] = round(adj / 100, 4)
        if stated_se is not None:
            se_tol = tolerance(stated_se)
            row["stated_se"] = float(stated_se)
            row["se_agrees"] = se is not None and abs(se / 100 - float(stated_se)) <= max(se_tol, tolerance(r["unAdjStanErrorCrf"]) / 100) + 1e-9
        row["star_rating"] = int(r["qualRating"])
        row["method"] = r["typeMethodText"]
        row["record"] = f"{r['cmName']} | {r['crashType']} | {r['crashSeverityKABCO']} | {r['areaType']}"
        out.append(row)
    return out


def method_checks(records):
    out = []
    for node, crfid, stated, contradiction in METHOD_CHECKS:
        r = records[crfid]
        out.append({
            "node": node,
            "crfid": int(crfid),
            "stated_method": stated,
            "record_method": r["typeMethodText"],
            "record_rtm_addressed": r["bai_14"],
            "record_title": r["title"],
            "star_rating": int(r["qualRating"]),
            "agrees": contradiction not in r["typeMethodText"].lower(),
        })
    return out


def unchecked(records):
    """Records from the studies the checks cite that no check compares, for authors to read."""
    checked = {c[1] for c in CMF_CHECKS}
    studies = {records[c[1]]["studyid"] for c in CMF_CHECKS}
    out = []
    for crfid, r in sorted(records.items(), key=lambda kv: (kv[1]["studyid"], int(kv[0]))):
        if r["studyid"] in studies and crfid not in checked:
            se = num(r["unAdjStanErrorCrf"])
            out.append({
                "crfid": int(crfid),
                "studyid": int(r["studyid"]),
                "countermeasure": r["cmName"],
                "cmf": num(r["accModFactor"]),
                "se": None if se is None else round(se / 100, 4),
                "star_rating": int(r["qualRating"]),
                "crash_type": r["crashType"],
                "severity": r["crashSeverityKABCO"],
                "area": r["areaType"],
                "where": ", ".join(x for x in (r["municipality"], r["state"]) if x not in MISSING),
            })
    return out


def require_nodes():
    graph = os.environ.get("YIDAM_GRAPH")
    if not graph:
        raise SystemExit("cmf-clearinghouse: $YIDAM_GRAPH not set; the step's reads must admit the corpus nodes")
    with open(graph, encoding="utf-8") as fh:
        text = fh.read()
    for node in NODES + (US_NODE,):
        if node not in text:
            raise SystemExit(f"cmf-clearinghouse: {node} is not in the resolved corpus")


def fmt(value):
    if value is None:
        return "null"
    if isinstance(value, bool):
        return "true" if value else "false"
    if isinstance(value, str):
        return '"' + value.replace("\\", "\\\\").replace('"', '\\"') + '"'
    return repr(value)


def emit_rows(lines, key, rows):
    lines.append(f"{key}:")
    for row in rows:
        items = list(row.items())
        lines.append(f"  - {items[0][0]}: {fmt(items[0][1])}")
        lines.extend(f"    {k}: {fmt(v)}" for k, v in items[1:])


def main():
    if sys.argv[1:] == ["--fetch"]:
        fetch()
        return
    require_nodes()
    meta, records = load()
    checks = cmf_checks(records)
    methods = method_checks(records)
    stars = Counter(r["qualRating"] for r in records.values())
    places = Counter(jurisdiction(r) for r in records.values())
    us = sum(n for k, n in places.items() if k.startswith("United States ("))
    named = sum(n for k, n in places.items() if k != "not stated")

    lines = [
        "format_version: 1",
        "method:",
        "  connector: .yidam/capabilities/cmf-clearinghouse.py",
        "  source:",
        f"    url: {fmt(meta['url'])}",
        f"    dictionary: {fmt(meta['dictionary'])}",
        f"    page_last_update: {fmt(meta['page_last_update'])}",
        f"    retrieved: {fmt(meta['retrieved'])}",
        f"    full_file_sha256: {fmt(meta['sha256'])}",
        f"    full_file_bytes: {meta['bytes']}",
        f"    projection_sha256: {fmt(sha256(os.path.join(FIXTURE, PROJECTION)))}",
        "  rule: |",
        "    Each check names a corpus node, the Clearinghouse record (crfid) its study gave, and",
        "    the CMF the node states. The record's CMF is accModFactor; its standard error is",
        "    unAdjStanErrorCrf, given in percent and divided by 100 here, with the HSM-adjusted one",
        "    beside it where the record has one. A CMF agrees when it is within half a unit of the",
        "    stated figure's last decimal; a standard error agrees within the coarser of the two",
        "    roundings. A method check agrees unless the record's method coding names a method",
        "    the node records the study as not using. Jurisdiction normalises the free-text",
        "    country field; a record with no country but a list of two-letter state codes counts as",
        "    United States, and one with neither as not stated.",
        "signals:",
    ]
    for node in NODES:
        mine = [c for c in checks if c["node"] == node]
        theirs = [m for m in methods if m["node"] == node]
        lines.append(f"  - node: {node}")
        lines.append(f"    cmf_checks: {len(mine)}")
        lines.append(f"    cmf_checks_agreeing: {sum(c['agrees'] for c in mine)}")
        if any("se_agrees" in c for c in mine):
            lines.append(f"    cmf_se_checks: {sum('se_agrees' in c for c in mine)}")
            lines.append(f"    cmf_se_checks_agreeing: {sum(c.get('se_agrees', False) for c in mine)}")
        if theirs:
            lines.append(f"    cmf_method_coding_agrees: {fmt(all(m['agrees'] for m in theirs))}")
        lines.append(f"    cmf_star_rating_min: {min(c['star_rating'] for c in mine)}")
        lines.append(f"    cmf_star_rating_max: {max(c['star_rating'] for c in mine)}")
    lines += [
        f"  - node: {US_NODE}",
        f"    cmf_records_jurisdiction_named: {named}",
        f"    cmf_records_united_states: {us}",
        f"    cmf_us_share_of_named: {round(us / named, 3)}",
        "database:",
        f"  records: {len(records)}",
        "  by_star_rating:",
    ]
    for k in sorted(stars, key=int):
        lines.append(f"    \"{k}\": {stars[k]}")
    lines.append("  by_jurisdiction:")
    for k, n in sorted(places.items(), key=lambda kv: (-kv[1], kv[0])):
        if n >= 10 or k == "not stated":
            lines.append(f"    {fmt(k)}: {n}")
    lines.append(f"    \"other, under 10 records each\": {sum(n for k, n in places.items() if n < 10 and k != 'not stated')}")
    emit_rows(lines, "checks", checks)
    emit_rows(lines, "method_checks", methods)
    emit_rows(lines, "unchecked_records_from_cited_studies", unchecked(records))

    out = os.path.join(os.environ["YIDAM_OUT"], ".yidam", "computed")
    os.makedirs(out, exist_ok=True)
    with open(os.path.join(out, "cmf-clearinghouse.yml"), "w", encoding="utf-8") as fh:
        fh.write("\n".join(lines) + "\n")


if __name__ == "__main__":
    main()
