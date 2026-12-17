# UniClave: Student Housing Market Screener — v1 Plan

## Goal
Rank about **25 university markets for student housing** using free public data.

v1 is built in two stages:
1. **Jupyter notebook** (`notebooks/01_student_housing_rankings.ipynb`): pull the
   data, build one table with a row per market, score it, and look at the results.
2. **Streamlit app** (later): once the notebook's numbers look right, move the same
   logic into `uniclave/` and put a dashboard with weight sliders on top of it.

Multifamily markets, job data, supply data and rent-index data are out of scope for
v1 (see "Later" below).

## Core design decisions

1. **A market is a university plus the area around it.**
   - Each university is placed at its campus location (from College Scorecard).
   - The market is every Census ZIP area (ZCTA) whose center is within 3 miles of
     campus, plus any ZCTA that comes within 1 mile of campus. The second rule
     catches college towns, where the campus ZCTA is almost all campus and the town
     is a large ZCTA next door. ZCTA locations come from the Census TIGERweb map
     service.
   - Census figures for the market are combined across those ZCTAs: population is
     summed; income and rent are averaged, weighted by population (or by renter
     households for rent).

2. **Download first, then analyze.** Raw downloads go into `data/raw/`, cleaned
   tables into `data/processed/`. The notebook (and later the app) reads only
   `data/processed/`, so re-running it is fast and doesn't hit the APIs.

3. **Scores are relative.** Each metric becomes a 0–100 percentile *within the
   ~25 markets being compared*. Where lower is better, the scale is flipped. The
   total score is the weighted average.

## Data sources (all free)

| Source | What we use | Level | Access |
|---|---|---|---|
| Census ACS 5-year | Total population, median household income, median gross rent | ZCTA | API (free key) |
| College Scorecard | University name, campus location, current enrollment | University | API (api.data.gov key) |
| IPEDS (Fall Enrollment) | Enrollment for past years, to measure growth | University | Read through the College Scorecard API |
| Census TIGERweb | Which ZCTAs are near each campus, and their center points | ZCTA | Map service API (no key) |

## Starting metrics and default weights

| Metric | Source | Better when | Weight |
|---|---|---|---|
| Total enrollment | Scorecard | Higher | 30 |
| Enrollment growth (5 yr) | IPEDS | Higher | 25 |
| Median gross rent | ACS | Higher (pricing power) | 20 |
| Median household income | ACS | Higher | 15 |
| Population | ACS | Higher | 10 |

The weights are a starting point to adjust after seeing the first results. Two
optional extras that use the same ACS pull, if useful: rent as a share of income,
and the share of residents aged 18–24.

## Choosing the ~25 markets
Rule: **the 25 largest four-year universities by undergraduate enrollment,
leaving out schools that are mostly online** (online students don't need housing
near campus). A school is left out if Scorecard marks it online-only, more than
half its undergraduates are part-time, it is for-profit, or it is on a short
hand-checked list (currently Liberty University). The notebook shows every school
it leaves out and why.

The list is saved as `data/reference/markets.csv`, so later steps always run on
the same set. It also keeps each school's Carnegie campus type (mostly commuter vs.
mostly residential) and its estimated off-campus room-and-board cost.

## Student life, safety and other factors (after the core ranking)
Student housing demand depends on more than size and rent. These factors get added
as their own metric groups once the core ranking works. Each one starts at weight
0 until its data has been checked.

| Group | Metric | Free source | Notes |
|---|---|---|---|
| Housing demand | On-campus beds per student (fewer beds = more students renting off campus) | IPEDS Institutional Characteristics | Probably the most useful addition |
| Housing demand | Commuter vs. residential campus | Carnegie classification (already pulled) | |
| Housing demand | Share of students from out of state | IPEDS Fall Enrollment (residence) | Out-of-state students rarely live with family |
| Athletics | Athletics revenue and spending; NCAA division and conference | Equity in Athletics (EADA); IPEDS | Big-time sports draw students and visitors |
| Safety on campus | Crimes reported on campus per 1,000 students | Campus Safety and Security (Clery Act) | |
| Safety around campus | Violent and property crime in the city | FBI Crime Data Explorer (works with the api.data.gov key) | Police reporting coverage varies by city |
| Social / nightlife | Bars and restaurants per 1,000 residents near campus | Census ZIP Code Business Patterns | A rough stand-in for nightlife |
| Social / party culture | Liquor and drug disciplinary referrals per 1,000 students | Campus Safety and Security (Clery Act) | Reflects enforcement as much as behavior |
| Demand quality | Admission rate, first-year retention | College Scorecard | Steadier demand at selective schools |
| Area | Walkability and transit | EPA Smart Location Database | |

Not available as free national data: Greek life size, party-school rankings,
purpose-built student housing supply (CoStar, Yardi and similar charge for it),
and school rules requiring freshmen to live on campus. These can be added by hand
for the 25 markets if they matter.

## Milestones

| # | Milestone | You can do this when it's done |
|---|---|---|
| 0 | Python installed, environment set up | Open Jupyter in this folder |
| 1 | Market list + College Scorecard / IPEDS pull | See the 25 schools with enrollment and growth (done) |
| 2 | ACS pull + ZCTA-to-market matching | See income, rent and population per market (done) |
| 3 | Scoring in the notebook | A ranked table you can sanity-check |
| 4 | Student life, safety and other factors | Rank with on-campus beds, athletics, crime and nightlife included |
| 5 | Move logic into `uniclave/`, build Streamlit app | Rank markets with weight sliders in a browser |

## Known limits to keep in mind
- ZCTAs (Census "ZIP" areas) are close to, but not exactly, USPS ZIP codes.
- ACS 5-year data lags about 2 years and has margins of error in small areas.
- ACS counts students where they live during the school year, so campus areas
  can show low median incomes. Income is a weak signal here; keep its weight modest.
- Enrollment counts students in total, including online-only students at some
  schools; check outliers by hand.
- A fixed radius fits a college town better than a big city; revisit the distance
  if city campuses look odd.

## Later (after v1)
- Multifamily markets and a multifamily weight preset.
- BLS unemployment and job growth, Census building permits (new supply), Zillow
  and Redfin rent and price trends, using the HUD ZIP crosswalk.
- City/state rollups, map, CSV export.

The placeholder modules for these sources (`uniclave/sources/bls.py`,
`permits.py`, `zillow_redfin.py`) stay in the repo but aren't used in v1.
