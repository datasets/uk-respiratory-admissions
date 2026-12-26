How bad is this winter's flu for England's hospitals? This dataset gives the weekly rate of hospital and intensive care admissions with flu in England since 2015, with the share of flu tests coming back positive, and weekly COVID-19 hospital admissions since 2020, from the UK Health Security Agency's data dashboard. It is updated weekly.

## What stands out

- **This winter's flu admission rate is the second highest in the series so far.** Flu hospital admissions reached about 15.6 per 100,000 in the week of 30 November 2026 (provisional), above the peak of every season except 2022-23 (18.1) and just above 2024-25 (15.4), and earlier in the winter than most peaks. But this is the first winter in which reporting is open to all acute trusts as a pilot (64 reported in the week of 30 November) rather than a sentinel network, and on intensive care admissions, which all trusts are required to report, this winter's peak so far (0.51 per 100,000, in the week of 7 December) is below 2017-18, 2018-19, 2022-23 and 2024-25.
- **Hospital admission rates have been far higher since the pandemic.** Before 2020, peaks ranged from 2.6 to 7.9 admissions per 100,000 a week; three of the four full seasons since 2022 have passed 10. Intensive care peaks have not risen in the same way, possibly because more patients are tested or because of which hospitals report.
- **COVID-19 admissions are a small fraction of their peak.** About 1,500 people a week were admitted to hospital with COVID-19 in October 2026, against nearly 26,000 in the week of 4 January 2021.

## Data

- `data/flu-season-peaks.csv`: the highest weekly flu admission rate in each season since 2015-16.
- `data/flu-weekly.csv`: weekly flu hospital admissions and intensive care (ICU or HDU) admissions per 100,000 catchment population, and flu test positivity, from the week of 29 June 2015 (positivity from July 2017). The week of 28 December 2015 is missing in the source.
- `data/covid-weekly.csv`: weekly COVID-19 hospital admissions in England since August 2020.

Weeks start on Monday. Seasons run from July to June.

## Method and caveats

Flu admission rates come from UKHSA's SARI Watch surveillance, counting new admissions with laboratory-confirmed flu per 100,000 people in the reporting hospitals' catchment areas. Until 2025-26 a sentinel network of hospitals reported general admissions; from 2026-27 reporting is open to all acute trusts as a pilot (64 trusts reported in the week of 30 November), so this winter is not strictly comparable with earlier ones. Testing policy also changed after the pandemic, which may push recent admission rates up; intensive care admissions, which all trusts are required to report, are a steadier guide over time. SARI Watch figures are provisional and revised for weeks afterwards (the week of 30 November rose from 14.9 in UKHSA's 10 December report to 15.6 on the dashboard by 26 December), so the latest weeks and this season's peak are not settled. In the ICU series, the source has two values for 1 January 2018 (0.40 and 0.51); the build keeps 0.51. COVID-19 admissions come from NHS England, are published monthly with a lag of about seven weeks, and count patients admitted with COVID-19, not only because of it.

## Source and licence

UK Health Security Agency, [UKHSA data dashboard](https://ukhsa-dashboard.data.gov.uk/), from its public API, retrieved 19 December 2026 and archived in `archive/`. "All content is available under the Open Government Licence v3.0, except where otherwise stated" ([dashboard](https://ukhsa-dashboard.data.gov.uk/about)). Contains public sector information licensed under the Open Government Licence v3.0.

## Upkeep

Living, updated weekly. UKHSA updates the dashboard on Thursdays; a GitHub Action (`.github/workflows/update.yml`) re-downloads the series every Friday (`scripts/fetch.sh`), rebuilds the CSVs (`scripts/build.py`) and commits them when they change, after a data check.
