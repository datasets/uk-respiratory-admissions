"""Build data/*.csv from the UKHSA dashboard downloads in archive/."""
import csv, datetime, json, os
from collections import defaultdict

ROOT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..")
A, D = os.path.join(ROOT, "archive"), os.path.join(ROOT, "data")


def load(metric):
    rows = json.load(open(os.path.join(A, f"{metric}.json")))
    assert {(r["stratum"], r["sex"], r["age"]) for r in rows} == {("default", "all", "all")}
    return {r["date"]: r["metric_value"] for r in rows}


def season(day):
    """Flu seasons here run from the week starting in July to the end of June (the
    series' first week, starting 29 June 2015, is left out of the season peaks)."""
    y = day.year if day.month >= 7 else day.year - 1
    return f"{y}-{(y + 1) % 100:02d}"


adm = load("influenza_healthcare_hospitalAdmissionRateByWeek")
icu = load("influenza_healthcare_ICUHDUadmissionRateByWeek")
pos = load("influenza_testing_positivityByWeek")
weeks = sorted(set(adm) | set(icu) | set(pos))
fmt = lambda v, nd: "" if v is None else f"{v:.{nd}f}"
with open(os.path.join(D, "flu-weekly.csv"), "w", newline="") as f:
    w = csv.writer(f, lineterminator="\n")
    w.writerow(["week_start", "season", "admission_rate_per_100k", "icu_hdu_admission_rate_per_100k", "positivity_pct"])
    for d in weeks:
        w.writerow([d, season(datetime.date.fromisoformat(d)), fmt(adm.get(d), 2), fmt(icu.get(d), 2), fmt(pos.get(d), 2)])

last_week = max(adm)
peaks = {}
for d, v in adm.items():
    s = season(datetime.date.fromisoformat(d))
    if s not in peaks or v > peaks[s][1]:
        peaks[s] = (d, v)
with open(os.path.join(D, "flu-season-peaks.csv"), "w", newline="") as f:
    w = csv.writer(f, lineterminator="\n")
    w.writerow(["season", "season_start", "peak_admission_rate_per_100k", "peak_week_start", "complete"])
    current = season(datetime.date.fromisoformat(last_week))
    counts = defaultdict(int)
    for d in adm:
        counts[season(datetime.date.fromisoformat(d))] += 1
    for s in sorted(peaks):
        if counts[s] < 26 and s != current:  # the series starts in the last days of June 2015
            continue
        w.writerow([s, int(s[:4]), f"{peaks[s][1]:.2f}", peaks[s][0], "false" if s == current else "true"])

covid = load("COVID-19_healthcare_admissionByDay")
weekly = defaultdict(float)
for d, v in covid.items():
    day = datetime.date.fromisoformat(d)
    weekly[(day - datetime.timedelta(days=day.weekday())).isoformat()] += v
first, last = min(covid), max(covid)
with open(os.path.join(D, "covid-weekly.csv"), "w", newline="") as f:
    w = csv.writer(f, lineterminator="\n")
    w.writerow(["week_start", "admissions", "complete_week"])
    for wk in sorted(weekly):
        start = datetime.date.fromisoformat(wk)
        complete = all((start + datetime.timedelta(days=i)).isoformat() in covid for i in range(7))
        w.writerow([wk, round(weekly[wk]), "true" if complete else "false"])
print(len(weeks), "flu weeks to", last_week, ";", len(weekly), "covid weeks", first, "to", last)
