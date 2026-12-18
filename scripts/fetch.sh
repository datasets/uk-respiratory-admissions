#!/bin/sh
# Download England's flu and COVID-19 hospital metrics from the UKHSA data dashboard API into archive/.
set -e
cd "$(dirname "$0")/.."
python3 - <<'PY'
import json, urllib.request
UA = "datahub-commons-refresh/1.0 (+https://github.com/datasets; hello@datahub.io)"
B = "https://api.ukhsa-dashboard.data.gov.uk/themes/infectious_disease/sub_themes/respiratory/topics"
METRICS = [("Influenza", "influenza_healthcare_hospitalAdmissionRateByWeek"), ("Influenza", "influenza_healthcare_ICUHDUadmissionRateByWeek"),
           ("Influenza", "influenza_testing_positivityByWeek"), ("COVID-19", "COVID-19_healthcare_admissionByDay")]
for topic, metric in METRICS:
    url, rows = f"{B}/{topic}/geography_types/Nation/geographies/England/metrics/{metric}?age=all&page_size=365", []
    while url:
        d = json.load(urllib.request.urlopen(urllib.request.Request(url, headers={"User-Agent": UA}), timeout=120))
        rows += d["results"]
        url = d["next"]
    assert len(rows) == d["count"], metric
    json.dump(rows, open(f"archive/{metric}.json", "w"))
    print(metric, len(rows), rows[0]["date"], rows[-1]["date"])
PY
