How bad is this winter's flu for England's hospitals? This dataset gives the weekly rate of hospital and intensive care admissions with flu in England since 2015, with the share of flu tests coming back positive, and weekly COVID-19 hospital admissions since 2020, from the UK Health Security Agency's data dashboard. It is updated weekly.

## What stands out

- **This winter's flu wave is already the second worst since 2015.** Flu hospital admissions reached 15.7 per 100,000 people in the week of 30 November 2026, above the peak of every season except 2022-23 (18.1 per 100,000), and earlier in the winter than most peaks.
- **Flu seasons have been far worse since the pandemic.** Before 2020, peaks ranged from 2.6 to 7.9 admissions per 100,000 a week; three of the four seasons since 2022 have passed 10.
- **COVID-19 admissions are a small fraction of their peak.** About 1,500 people a week were admitted to hospital with COVID-19 in October 2026, against nearly 26,000 in the week of 4 January 2021.

## Data

- `data/flu-season-peaks.csv`: the highest weekly flu admission rate in each season since 2015-16.
- `data/flu-weekly.csv`: weekly flu hospital admissions and intensive care (ICU or HDU) admissions per 100,000 people, and flu test positivity, since July 2015 (positivity from July 2017).
- `data/covid-weekly.csv`: weekly COVID-19 hospital admissions in England, August 2020 to October 2026.

Weeks start on Monday. Seasons run from July to June.

## Method and caveats

Flu admission rates come from UKHSA's surveillance of hospitals in England, counting new admissions with laboratory-confirmed flu, scaled to the population. The number of hospitals reporting and the amount of testing have changed over time, and testing rose after the pandemic, which can make recent seasons look worse than older ones relative to the true burden; positivity helps show whether a rise reflects more flu or more testing. Recent weeks can be revised. The COVID-19 series counts patients admitted with COVID-19, not only because of it, and ends in October 2026.

## Source and licence

UK Health Security Agency, [UKHSA data dashboard](https://ukhsa-dashboard.data.gov.uk/), from its public API, retrieved 19 December 2026 and archived in `archive/`. "All content is available under the Open Government Licence v3.0, except where otherwise stated" ([dashboard](https://ukhsa-dashboard.data.gov.uk/about)). Contains public sector information licensed under the Open Government Licence v3.0.

## Upkeep

Living, updated weekly. UKHSA updates the dashboard on Thursdays; a GitHub Action (`.github/workflows/update.yml`) re-downloads the series every Friday (`scripts/fetch.sh`), rebuilds the CSVs (`scripts/build.py`) and commits them when they change, after a data check.
