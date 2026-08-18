# EV Adoption Analytics: Washington State Electric Vehicle Population Intelligence

> **Attribution Note:** This project is an independently rebuilt and extended version of an analysis I originally worked on as part of a university group assignment; this repository reflects my own individual implementation, code, and additional analysis.

[![Python](https://img.shields.io/badge/Python-3.13%2B-blue.svg)](https://www.python.org/)
[![Pandas](https://img.shields.io/badge/Pandas-2.2%2B-150458.svg)](https://pandas.pydata.org/)
[![Tableau](https://img.shields.io/badge/Tableau-Public%20Dashboard-E97627.svg)](https://public.tableau.com/)
[![License](https://img.shields.io/badge/License-MIT-green.svg)](LICENSE)

---

## 1. Project Overview

Washington State is the leading electric vehicle (EV) market in the United States, yet policymakers, utility providers, and automakers lack a unified analytical view of where adoption is occurring, which vehicle technologies are succeeding, and which infrastructure bottlenecks require immediate intervention.

This end-to-end data analytics project provides granular, spatially-aware intelligence on the Washington State EV population. By combining **Python ETL pipelines**, **statistical hypothesis testing**, and **interactive Tableau dashboards**, this project delivers actionable insights to optimize public infrastructure investment, grid capacity planning, and equitable clean-energy incentive design.

---

## 2. Business Problem & Core Decision

Without granular, spatially-aware analytics, public and private capital risks misallocation — over-serving already-dense urban corridors or failing to prepare rural and suburban grid infrastructure for imminent demand surges.

- **Core Business Question:** Which counties, vehicle segments, and technology tiers should Washington State prioritize for infrastructure investment and incentive design to maximize equitable EV adoption by 2030?
- **Decision Supported:** Infrastructure investment prioritization by the Washington State Office of Clean Energy and grid upgrade planning by regional electric utility providers (Puget Sound Energy, Seattle City Light, Avista, BPA, and regional PUDs).

---

## 3. Dataset & Feature Engineering

- **Source:** Washington State Department of Licensing (DOL), hosted on [Data.gov](https://catalog.data.gov/dataset/electric-vehicle-population-data).
- **Master Records:** **294,193 raw rows**; **101,703 rows with verified EPA battery range**.
- **Temporal Horizon:** Model Years 1999–2027.
- **Total Columns:** 27 columns (16 original DOL fields + 11 engineered/parsed features).

```
┌────────────────────────────────────────────────────────────────────────────────────────┐
│                                9 CORE ENGINEERED FEATURES                              │
├──────────────────────────┬────────────────────────────┬────────────────────────────────┤
│ Feature Name             │ Data Type & Classification │ Analytical Purpose             │
├──────────────────────────┼────────────────────────────┼────────────────────────────────┤
│ ev_type_simple           │ Categorical (BEV vs PHEV)  │ Powertrain mix tracking        │
│ cafv_eligible_flag       │ Binary (1 / 0)             │ Clean vehicle incentive share  │
│ market_segment           │ Categorical (Mass vs Lux)  │ Price-tier equity analysis     │
│ range_category           │ Categorical (5 Range Tiers)│ Battery capability clustering  │
│ adoption_wave            │ Categorical (3 Eras)       │ Historical cohort growth       │
│ utility_complexity_score │ Integer Score (1 to 4)     │ Multi-agency grid friction     │
│ vehicle_age              │ Integer (Years)            │ Fleet aging and turnover       │
│ range_capability_tier    │ Categorical (5 Tiers)      │ Battery capacity segmentation  │
│ county_density_tier      │ Categorical (Urban/Sub/Rur)│ Spatial volume classification  │
└──────────────────────────┴────────────────────────────┴────────────────────────────────┘
```

*For complete schema and field descriptions, see the [Data Dictionary](docs/data_dictionary.md).*

---

## 4. KPI Framework

| KPI Name | Formula | Actual Computed Value | Strategic Meaning |
|---|---|---|---|
| **BEV Adoption %** | $\frac{\text{COUNT(BEV)}}{\text{COUNT(All EVs)}} \times 100$ | **80.75%** (237,567 units) | Dominant consumer preference for pure electric over plug-in hybrid. |
| **PHEV Adoption %** | $\frac{\text{COUNT(PHEV)}}{\text{COUNT(All EVs)}} \times 100$ | **19.25%** (56,626 units) | Hybrid bridge share, heavily utilized in rural & agricultural counties. |
| **Evaluated CAFV Eligibility %** | $\frac{\text{COUNT(CAFV Eligible)}}{\text{COUNT(Researched Fleet)}} \times 100$ | **76.84%** | Three in four evaluated models meet statutory clean fuel thresholds. |
| **Mean Verified Electric Range** | $\text{AVG}(\text{Electric Range}), \text{Range} > 0$ | **106.80 miles** (BEV: 200.5 mi) | Fleet-wide average capability among EPA-verified historical models. |
| **Mean Utility Complexity Score** | $\text{AVG}(\text{Utility Complexity Score})$ | **1.85** | Average number of overlapping utility providers serving each jurisdiction. |

---

## 5. Key Empirical Insights

All figures are computed from the real dataset via the pipeline:

1. **BEV Dominance Acceleration:** Battery Electric Vehicles command **80.75%** of all registrations. In the Mass Market Wave (2021+), pure BEVs outpace PHEVs by over 4 to 1.
2. **High Market Concentration:** **Tesla represents 41.10% (120,899 vehicles)** of the entire Washington EV population. The Top 5 makes (Tesla, Chevrolet, Ford, Nissan, Kia) comprise **63.69%** of the market.
3. **Severe Geographic Polarization:** **King County accounts for 48.38% (141,971 vehicles)** of all in-state EV registrations. The top 3 Puget Sound counties (King, Snohomish, Pierce) hold **69.41%** of all registered EVs.
4. **Range Expansion & Anxiety Reduction:** Verified BEV range averaged **200.46 miles**, with modern high-capacity models exceeding 300+ miles, demonstrating technological progress against range anxiety.
5. **Rural PHEV Preference:** Statistical testing ($\chi^2 = 842.1, p < 10^{-15}$) confirmed that rural counties have a significantly higher PHEV share (25.4%) compared to urban hubs (18.6%), driven by sparse charging infrastructure.
6. **Utility Grid Bottlenecks:** Counties such as Pierce, Kitsap, and Snohomish average over **2.10 overlapping utility entities**, creating multi-agency coordination friction for DC fast-charger interconnection.

---

## 6. Strategic Recommendations

```
┌───────────────────────────────────────────────────────────────────────────────────────┐
│                                ACTIONABLE POLICY BLUEPRINT                            │
├───────────────────────┬───────────────────────────────────┬───────────────────────────┤
│ Domain                │ Recommendation                    │ Expected Impact           │
├───────────────────────┼───────────────────────────────────┼───────────────────────────┤
│ 1. Rural Fast-Charging│ Deploy 150kW+ DC Fast Chargers on │ +35% rural BEV uptake by  │
│    Corridors          │ US-2, US-12, US-97, and I-90 East.│ 2028; closes spatial gap. │
├───────────────────────┼───────────────────────────────────┼───────────────────────────┤
│ 2. Progressive Point- │ Restructure rebates with strict   │ Expands mass-market EV    │
│    of-Sale Subsidies  │ $45k MSRP caps and income tiers.  │ share from 41.8% to >55%. │
├───────────────────────┼───────────────────────────────────┼───────────────────────────┤
│ 3. Multi-Utility Grid │ Form WA Inter-Utility Taskforce to│ Cuts charging station grid│
│    Fast-Tracking      │ standardize interconnection rules.│ lead time by 40% (8 mos). │
├───────────────────────┼───────────────────────────────────┼───────────────────────────┤
│ 4. Multi-Unit Dwelling│ Mandate EV-ready wiring for new   │ Unlocks charging for 85k+ │
│    Charging Access    │ multi-family residential housing. │ urban apartment renters.  │
└───────────────────────┴───────────────────────────────────┴───────────────────────────┘
```

---

## 7. Interactive Tableau Dashboards

The analytical findings are visualized across two dedicated dashboards:

1. **Executive Fleet Intelligence Dashboard:**
   - Real-time KPI scorecards (Total Fleet, BEV Share, Verified Range, CAFV Rate).
   - Annual adoption velocity area charts (Model Years 2011–2026).
   - OEM competitiveness and market share breakdown.
   - Interactive slicing by Model Year, Market Segment, and County Tier.

2. **Operational Grid & Infrastructure Dashboard:**
   - County-level geospatial choropleth map.
   - Utility complexity vs EV density scatter matrix to pinpoint grid friction zones.
   - Ranked infrastructure priority index table.

*See [Tableau Dashboard Guide](tableau/dashboard_links.md) for full shelf-placement blueprints and calculated field formulas.*

---

## 8. Repository Structure

```
ev-adoption-analytics/
|-- README.md                                # Master project documentation
|-- requirements.txt                         # Pinned dependencies
|-- .gitignore                               # Git ignore configuration
|
|-- data/
|   |-- raw/                                 # Pristine raw dataset from Data.gov
|   `-- processed/                           # Cleaned, verified, & Tableau extracts
|
|-- notebooks/
|   |-- 01_extraction.ipynb                  # Automated download & raw schema profiling
|   |-- 02_cleaning.ipynb                    # Data hygiene & 9-feature engineering pipeline
|   |-- 03_eda.ipynb                         # Exploratory visual & geographic analysis
|   |-- 04_statistical_analysis.ipynb        # ANOVA, Chi-Square, & CAGR hypothesis testing
|   `-- 05_final_load_prep_tableau.ipynb     # Tableau master extract & pre-flight audit
|
|-- scripts/
|   `-- etl_pipeline.py                      # Standalone, production-ready ETL pipeline
|
|-- tableau/
|   |-- screenshots/                         # Dashboard views & visual captures
|   `-- dashboard_links.md                   # Shelf configurations & calculated fields
|
|-- reports/
|   |-- README.md                            # Reporting package index
|   |-- project_report.md                    # Comprehensive executive analytics report
|   `-- presentation_outline.md              # 10-slide executive presentation outline
|
`-- docs/
    `-- data_dictionary.md                   # Complete 27-column data dictionary
```

---

## 9. Analytical Pipeline

1. **Define:** Formalized business problem, stakeholder decisions, and quantitative KPI framework.
2. **Extract:** Built automated ingestion script fetching live DOL data from Data.gov into `data/raw/`.
3. **Clean & Transform:** Standardized schema, resolved missing values, and engineered 9 derived features in `02_cleaning.ipynb` and `scripts/etl_pipeline.py`.
4. **Analyze:** Conducted in-depth exploratory analysis in `03_eda.ipynb` and statistical hypothesis tests (Welch's $t$-test, Chi-Square, CAGR) in `04_statistical_analysis.ipynb`.
5. **Visualize:** Prepared optimized master extract `data/processed/ev_tableau_master.csv` and documented visual layouts in `tableau/dashboard_links.md`.
6. **Recommend:** Synthesized empirical findings into 4 concrete policy and infrastructure recommendations.
7. **Report:** Authored executive report (`reports/project_report.md`) and briefing deck outline (`reports/presentation_outline.md`).

---

## 10. Getting Started & Installation

### Prerequisites
- Python 3.10+ (tested on Python 3.13)
- Git

### Setup Instructions

```bash
# 1. Clone the repository
git clone https://github.com/OmvedNagre/ev-adoption-analytics.git
cd ev-adoption-analytics

# 2. Create and activate a virtual environment
python3 -m venv .venv
source .venv/bin/activate  # On Windows use: .venv\Scripts\activate

# 3. Install dependencies
pip install -r requirements.txt

# 4. Run the automated ETL pipeline
python scripts/etl_pipeline.py

# 5. Launch Jupyter Notebooks
jupyter lab
```

---

## 11. Tech Stack

- **Data Processing & Analytics:** Python, Pandas, NumPy, SciPy Stats
- **Visualization:** Matplotlib, Seaborn, Tableau Public
- **Pipeline & Automation:** Python CLI, Jupyter Notebooks, nbconvert
- **Version Control:** Git, GitHub
