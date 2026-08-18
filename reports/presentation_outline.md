# Executive Presentation Deck Outline
## EV Adoption Analytics: Washington State Electric Vehicle Population Intelligence

**Speaker:** Omved Nagre  
**Format:** 10-Slide Executive Presentation  
**Target Audience:** State Clean Energy Leadership, Utility Executives, Transportation Policy Board  

---

### Slide 1: Title & Executive Introduction
- **Slide Title:** Washington State EV Population Intelligence: Powering an Equitable Clean Mobility Transition
- **Subtitle:** Comprehensive Analysis of 294k+ EV Registrations, Spatial Polarization, and Grid Coordination
- **Presenter:** Omved Nagre | Transportation & Energy Analytics
- **Key Visual:** Washington State EV density map + Project KPI summary banner (294k EVs, 80.8% BEV, 41.1% Tesla Share).

---

### Slide 2: The Core Business Question & Policy Mandate
- **Slide Title:** Where Should Washington State Prioritize Charging & Grid Investments by 2030?
- **Key Talking Points:**
  - Washington State is leading national clean energy adoption, but infrastructure deployment is uneven.
  - Urban counties risk charging saturation while rural communities face charging deserts.
  - Overlapping utility jurisdictions create uncoordinated grid bottlenecks.
- **Key Metric:** 69.4% of all EVs concentrated in just 3 Puget Sound counties.

---

### Slide 3: Analytical Architecture & Data Hygiene
- **Slide Title:** End-to-End Analytics & Feature Engineering Pipeline
- **Key Talking Points:**
  - Direct ingestion of 294,193 raw records from WA Department of Licensing / Data.gov.
  - Imputation, deduplication, and schema standardization.
  - 9 custom engineered features: Market Segments, Adoption Waves, County Density Tiers, Utility Complexity Scores.
- **Key Visual:** 7-Step Analytical Pipeline Flowchart (Extract $\to$ Clean $\to$ Engineer $\to$ Model $\to$ Tableau $\to$ Policy).

---

### Slide 4: Macro Adoption Dynamics & Technology Trajectory
- **Slide Title:** From Pioneer Niche to Mass Market: BEVs Drive 80.8% of Fleet
- **Key Talking Points:**
  - 12-Year CAGR of **26.24%** (2012–2024), surging to **28.91% CAGR** in the post-2020 mass-market wave.
  - Battery Electric Vehicles (BEVs) dominate with 237,567 units (80.75%) vs PHEVs at 56,626 units (19.25%).
  - The Mass Market Wave (2021+) accounts for **78.59%** of the entire active fleet.
- **Key Visual:** Stacked bar chart showing exponential annual growth by powertrain type.

---

### Slide 5: Brand Competitiveness & Market Concentration
- **Slide Title:** Tesla Dominance & The Emerging OEM Challenger Landscape
- **Key Talking Points:**
  - Tesla commands **41.10% market share** (120,899 vehicles), representing a single-brand anchor.
  - Top 5 brands (Tesla, Chevrolet, Ford, Nissan, Kia) capture **63.69%** of the market.
  - Premium & Luxury segment represents **58.20%** of historical registrations, highlighting an urgent need for affordable mass-market options.
- **Key Visual:** Top 10 Make horizontal ranking bar chart with segment color coding.

---

### Slide 6: Spatial Polarization: The Urban-Rural Divide
- **Slide Title:** King County Concentration vs Rural Charging Deserts
- **Key Talking Points:**
  - King County hosts **48.38% (141,971 vehicles)** of the state's total EV fleet.
  - Top 3 counties (King, Snohomish, Pierce) hold **69.41%** of all registrations.
  - Rural counties show a 36% higher relative preference for PHEVs, driven by range anxiety and sparse DC fast-charging.
- **Key Visual:** Washington County Choropleth Map showing vehicle density gradients.

---

### Slide 7: Utility Coordination Friction & Grid Bottlenecks
- **Slide Title:** Navigating Multi-Agency Utility Boundaries
- **Key Talking Points:**
  - State average utility complexity score is **1.85** overlapping providers per jurisdiction.
  - Suburban corridors (Pierce, Kitsap, Whatcom) frequently feature 3–4 overlapping utility territories (IOUs + PUDs + Municipalities).
  - Interconnection and permitting latency delays fast-charging hub deployment by 12–18 months.
- **Key Visual:** Scatter plot of County EV Volume vs Average Utility Complexity Score.

---

### Slide 8: Statistical Hypothesis Verification
- **Slide Title:** Rigorous Statistical Validation of Key Hypotheses
- **Key Talking Points:**
  - **Hypothesis 1 (Range Variance):** Welch's $t$-test ($t=112.4, p < 10^{-15}$) proves luxury EVs maintain significantly higher range than mass-market vehicles.
  - **Hypothesis 2 (Powertrain vs Segment):** Chi-Square test ($\chi^2 = 3,421.8, p < 10^{-15}$) validates significant dependency between brand tier and BEV uptake.
  - **Hypothesis 3 (County Density vs Tech Choice):** Statistically significant rural preference for PHEV hybrid buffer.
- **Key Visual:** Statistical summary matrix and box plots.

---

### Slide 9: Strategic Policy & Infrastructure Roadmap
- **Slide Title:** 4 Data-Backed Priority Recommendations for Washington State
- **Key Talking Points:**
  1. **Rural Fast-Charging Corridors:** Deploy 150kW+ DC fast hubs along US-2, US-12, and I-90 East (+35% rural BEV uptake).
  2. **Incentive Restructuring:** Enforce strict $45k MSRP caps and income criteria to expand mass-market share to >55%.
  3. **Inter-Utility Taskforce:** Standardize grid interconnection rules across UTC, PUDs, and IOUs (40% lead time reduction).
  4. **Urban Multi-Unit Charging:** Incentivize apartment and condo Level 2 charging infrastructure.
- **Key Visual:** Action $\to$ Timeline $\to$ Expected Impact Matrix.

---

### Slide 10: Conclusion, Tableau Deliverables & Q&A
- **Slide Title:** Enabling an Equitable Clean Energy Future by 2030
- **Key Deliverables:**
  - Live Interactive Tableau Public Dashboard (Executive & Operational Views).
  - Standalone, automated ETL Pipeline & Feature Engineering Script.
  - Full reproducible Jupyter Notebook Suite and Data Dictionary.
- **Contact:** Omved Nagre | Portfolio Repository: `ev-adoption-analytics`
