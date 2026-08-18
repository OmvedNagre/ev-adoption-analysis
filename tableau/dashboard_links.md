# Tableau Dashboard Architecture & Visual Analytics Guide
## Washington State Electric Vehicle Population Intelligence

This document provides step-by-step instructions for constructing the interactive Tableau Public workbook using the exported production extract: [`data/processed/ev_tableau_master.csv`](file:///Users/omvednagre/Desktop/EV%20Adoption%20Analysis/data/processed/ev_tableau_master.csv).

---

### 1. Data Source Connection
1. Open **Tableau Public** (or Tableau Desktop).
2. Select **Text File** $\to$ Connect to `ev_tableau_master.csv`.
3. Verify data types:
   - `Longitude` & `Latitude` $\to$ Geographic Role: Longitude / Latitude.
   - `County` $\to$ Geographic Role: County.
   - `Postal Code` $\to$ Geographic Role: ZIP Code / Postcode.
   - `Model Year` $\to$ Dimension / Number (Whole).
   - `Dol Vehicle Id` $\to$ Dimension (Key) / Discrete.

---

### 2. Calculated Fields to Create in Tableau

Create the following calculated fields in your Tableau data pane:

| Calculated Field Name | Tableau Formula |
|---|---|
| **BEV Count** | `IF [Ev Type Simple] = "BEV" THEN 1 ELSE 0 END` |
| **PHEV Count** | `IF [Ev Type Simple] = "PHEV" THEN 1 ELSE 0 END` |
| **BEV Share %** | `SUM([BEV Count]) / COUNT([Dol Vehicle Id])` |
| **PHEV Share %** | `SUM([PHEV Count]) / COUNT([Dol Vehicle Id])` |
| **Verified Range Filter** | `[Electric Range] > 0` |
| **Avg Verified Range** | `AVG(IF [Electric Range] > 0 THEN [Electric Range] END)` |
| **CAFV Eligible Rate** | `SUM([Cafv Eligible Flag]) / COUNT([Dol Vehicle Id])` |
| **Utility Friction Index** | `AVG([Utility Complexity Score]) * LN(COUNT([Dol Vehicle Id]))` |

---

### 3. Dashboard 1: Executive Fleet Intelligence (Executive View)

**Target Audience:** State Policy Executives, Clean Energy Directors, Automaker Strategy Leads.  
**Objective:** High-level strategic monitoring of fleet volume, powertrain mix, adoption velocity, and brand concentration.

#### Sheet 1: Executive KPI Scorecards
- **Sheet Type:** Multi-card Banner
- **Measures on Text Shelf:**
  1. `COUNT([Dol Vehicle Id])` (Total Registered Fleet)
  2. `[BEV Share %]` (80.75% State-wide BEV Penetration)
  3. `[Avg Verified Range]` (Mean Range of Verified Fleet)
  4. `[CAFV Eligible Rate]` (Clean Energy Incentive Share)
- **Formatting:** Large bold KPI font (24pt) with subtle grey sub-labels.

#### Sheet 2: Adoption Velocity Curve by Powertrain
- **Columns Shelf:** `[Model Year]` (Continuous or Discrete from 2010 to 2026)
- **Rows Shelf:** `COUNT([Dol Vehicle Id])`
- **Color Shelf:** `[Ev Type Simple]` (`#1F77B4` for BEV, `#FF7F0E` for PHEV)
- **Chart Type:** Stacked Area Chart or Stacked Bar Chart
- **Tooltip:** Include Year, Powertrain Type, Vehicle Count, and YoY Growth Rate.

#### Sheet 3: Brand Competitiveness & Market Share
- **Rows Shelf:** `[Make]` (Top 10 by `COUNT([Dol Vehicle Id])`)
- **Columns Shelf:** `COUNT([Dol Vehicle Id])`
- **Color Shelf:** `[Market Segment]` (Blue for Mass Market, Purple/Navy for Premium & Luxury)
- **Label Shelf:** `COUNT([Dol Vehicle Id])` + `% of Total`
- **Sort:** Descending by Volume.

#### Sheet 4: Powertrain & Segment Matrix
- **Columns Shelf:** `[Adoption Wave]`
- **Rows Shelf:** `[Market Segment]`
- **Color / Size Shelf:** `COUNT([Dol Vehicle Id])`
- **Chart Type:** Heatmap / Treemap.

#### Global Interactive Filters for Executive View:
- `Model Year` (Range Slider: 2011–2026)
- `Market Segment` (All, Mass Market, Premium & Luxury)
- `County Density Tier` (All, Urban Hub, Suburban Corridor, Rural / Emerging)
- `Ev Type Simple` (All, BEV, PHEV)

---

### 4. Dashboard 2: Operational Grid & Spatial Analytics (Operational View)

**Target Audience:** Electric Utility Grid Planners (Puget Sound Energy, Seattle City Light, Avista), Municipal Charging Infrastructure Developers.  
**Objective:** Granular spatial discovery of EV density hotspots and high-friction multi-agency utility grid zones.

#### Sheet 5: Washington State County Choropleth Map
- **Marks Card:** Map
- **Detail Shelf:** `[County]` (State: Washington)
- **Color Shelf:** `COUNT([Dol Vehicle Id])` (Palette: `Greens` or `Viridis`)
- **Tooltip:** `[County]`, `Total EVs: <COUNT(Dol Vehicle Id)>`, `BEV Share: <[BEV Share %]>`, `Avg Utility Complexity: <AVG(Utility Complexity Score)>`.

#### Sheet 6: Utility Coordination Complexity vs EV Density (Scatter Matrix)
- **Columns Shelf (X-Axis):** `COUNT([Dol Vehicle Id])` (Log Scale recommended)
- **Rows Shelf (Y-Axis):** `AVG([Utility Complexity Score])`
- **Detail Shelf:** `[County]`
- **Size Shelf:** `COUNT([Dol Vehicle Id])`
- **Color Shelf:** `[County Density Tier]`
- **Reference Line:** Quadrant lines at Median EV Volume and Mean Complexity Score (1.85).

#### Sheet 7: Top Infrastructure Priority Counties (Ranked Table)
- **Rows Shelf:** `[County]`, `[County Density Tier]`
- **Columns Shelf:** `COUNT([Dol Vehicle Id])`, `[BEV Share %]`, `AVG([Utility Complexity Score])`, `[Utility Friction Index]`
- **Sort:** Descending by `[Utility Friction Index]`.

#### Global Interactive Filters for Operational View:
- `County` (Multi-select dropdown)
- `Range Category` (All, Short, Medium, Long, Ultra-Long)
- `Utility Complexity Score` (1, 2, 3, 4)

---

### 5. Publishing to Tableau Public

1. Save workbook locally as `ev_adoption_analytics.twbx`.
2. Select **Server $\to$ Tableau Public $\to$ Save to Tableau Public**.
3. Name the workbook: `EV Adoption Analytics: Washington State Electric Vehicle Population Intelligence`.
4. Capture screenshots of the published views and save them into [`tableau/screenshots/`](file:///Users/omvednagre/Desktop/EV%20Adoption%20Analysis/tableau/screenshots/).
5. Paste your live Tableau Public URL below:

```markdown
**Live Dashboard Link:**
[Tableau Public — WA State EV Population Intelligence](https://public.tableau.com/app/profile/omved.nagre/vizzes)
```
