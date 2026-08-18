# Data Dictionary — EV Adoption Analytics
## Washington State Electric Vehicle Population Intelligence

This document details the schema, data types, business definitions, and analytical roles for all **27 fields** (16 original + 11 engineered/parsed) in the processed EV dataset (`data/processed/ev_population_cleaned.csv`).

---

### Dataset Summary
- **Primary Source:** Washington State Department of Licensing (DOL), via [Data.gov](https://catalog.data.gov/dataset/electric-vehicle-population-data)
- **Granularity:** One row per registered Battery Electric Vehicle (BEV) or Plug-in Hybrid Electric Vehicle (PHEV)
- **Master Row Count:** 294,193 records
- **Verified-Range Subset:** 101,703 records (`electric_range > 0`)
- **Temporal Coverage:** Model Years 1999–2027

---

### Column Schema & Specifications

| # | Column Name | Physical Type | Logical Role | Business Definition & Analytical Usage | Sample Values |
|---|---|---|---|---|---|
| 1 | `vin_1_10` | String | Dimension | First 10 characters of the Vehicle Identification Number; used for vehicle validation and model identification. | `5YJ3E1EA5L`, `1G1RD6E47D` |
| 2 | `county` | String | Dimension (Geo) | Washington State county of registration; foundational geographic segmentation attribute. | `King`, `Pierce`, `Snohomish` |
| 3 | `city` | String | Dimension (Geo) | Municipal city of vehicle registration. | `Seattle`, `Bellevue`, `Tacoma` |
| 4 | `state` | String | Dimension (Geo) | State of vehicle registration (WA constitutes 99.74% of the dataset; remainder captures military/interstate relocations). | `WA`, `CA`, `VA` |
| 5 | `postal_code` | String | Dimension (Geo) | 5-digit postal code of registration address. | `98101`, `98052`, `98402` |
| 6 | `model_year` | Integer | Dimension (Time) | Manufacturer model year; core dimension for time-series growth and cohort tracking. | `2018`, `2021`, `2024` |
| 7 | `make` | String | Dimension | Vehicle manufacturer brand name; basis for brand dominance, HHI calculation, and competitiveness analysis. | `TESLA`, `CHEVROLET`, `FORD`, `NISSAN` |
| 8 | `model` | String | Dimension | Specific vehicle model name. | `MODEL 3`, `MODEL Y`, `BOLT EV`, `LEAF` |
| 9 | `electric_vehicle_type` | String | Dimension | Formal statutory vehicle classification string from DOL. | `Battery Electric Vehicle (BEV)`, `Plug-in Hybrid Electric Vehicle (PHEV)` |
| 10 | `clean_alternative_fuel_vehicle_cafv_eligibility` | String | Dimension | Detailed state statutory eligibility status for clean alternative fuel vehicle tax incentives. | `Clean Alternative Fuel Vehicle Eligible`, `Not eligible due to low battery range` |
| 11 | `electric_range` | Float | Measure | EPA-rated all-electric driving range in miles. Note: `0` indicates range unresearched under recent registration rules; non-zero values reflect verified test ratings. | `0.0`, `215.0`, `308.0`, `32.0` |
| 12 | `legislative_district` | Integer | Dimension (Policy) | Washington State legislative district ID (1–49); enables policy and constituency impact analysis. | `43`, `48`, `11`, `-1` |
| 13 | `dol_vehicle_id` | Integer | Identifier | Unique surrogate key assigned by the WA Department of Licensing. Primary count measure (`COUNT(dol_vehicle_id)`). | `102765120`, `166294418` |
| 14 | `vehicle_location` | String | Metadata | Textual geospatial point string format (`POINT (longitude latitude)`). | `POINT (-122.33207 47.60621)` |
| 15 | `electric_utility` | String | Dimension | Raw text string of one or more electric utility service providers operating in that vehicle's jurisdiction. | `PUGET SOUND ENERGY INC`, `CITY OF SEATTLE - (WA)` |
| 16 | `2020_census_tract` | Float | Dimension (Geo) | 11-digit US Census tract FIPS code from the 2020 decennial census. | `53033005600`, `53053070703` |
| 17 | `ev_type_simple` | String | Dimension *(Engineered)* | Simplified binary powertrain classification (`BEV` vs `PHEV`). | `BEV`, `PHEV` |
| 18 | `cafv_eligible_flag` | Integer | Measure *(Engineered)* | Clean binary flag (1 = Clean Alternative Fuel Vehicle Eligible, 0 = Ineligible / Unresearched). | `1`, `0` |
| 19 | `market_segment` | String | Dimension *(Engineered)* | Market tier segmentation based on brand positioning: `Premium & Luxury` vs `Mass Market`. | `Premium & Luxury`, `Mass Market` |
| 20 | `range_category` | String | Dimension *(Engineered)* | 5-tier battery capability bucket: `Unverified / Unknown`, `Short Range (<50 mi)`, `Medium Range (50-150 mi)`, `Long Range (150-250 mi)`, `Ultra-Long Range (250+ mi)`. | `Ultra-Long Range (250+ mi)`, `Short Range (<50 mi)` |
| 21 | `adoption_wave` | String | Dimension *(Engineered)* | Market adoption era bucket: `Pioneer Era (<2016)`, `Early Growth Wave (2016-2020)`, `Mass Market Wave (2021+)`. | `Mass Market Wave (2021+)` |
| 22 | `utility_complexity_score` | Integer | Measure *(Engineered)* | Quantitative count of distinct overlapping electric utility providers serving the registration area (1 to 4). | `1`, `2`, `3`, `4` |
| 23 | `vehicle_age` | Integer | Measure *(Engineered)* | Calculated vehicle age in years relative to analytical reference base year 2026 (`2026 - model_year`). | `2`, `5`, `8` |
| 24 | `range_capability_tier` | String | Dimension *(Engineered)* | Granular capability classification (`Extended Range BEV`, `Standard Range BEV`, `City BEV / Long PHEV`, `Standard PHEV`, `Standard Compliance / Unreported`). | `Extended Range BEV`, `Standard PHEV` |
| 25 | `county_density_tier` | String | Dimension *(Engineered)* | County volume classification: `Urban Hub (>10k)`, `Suburban Corridor (1k-10k)`, `Rural / Emerging (<1k)`. | `Urban Hub (>10k)`, `Rural / Emerging (<1k)` |
| 26 | `longitude` | Float | Measure (Geo) *(Engineered)* | Extracted longitude coordinate for GIS and spatial mapping. | `-122.33207` |
| 27 | `latitude` | Float | Measure (Geo) *(Engineered)* | Extracted latitude coordinate for GIS and spatial mapping. | `47.60621` |

---

### Key Formulas & Transformation Rules

1. **BEV Simplification:**
   $$\text{ev\_type\_simple} = \begin{cases} \text{'BEV'} & \text{if 'Battery' is in } \text{electric\_vehicle\_type} \\ \text{'PHEV'} & \text{otherwise} \end{cases}$$

2. **Utility Complexity Score:**
   $$\text{utility\_complexity\_score} = \max\left(1, \, \text{Count}(\text{Unique Utility Entities in } \text{electric\_utility})\right)$$

3. **Adoption Wave Segmentation:**
   $$\text{adoption\_wave} = \begin{cases} \text{'Pioneer Era (<2016)'} & \text{if } \text{model\_year} \le 2015 \\ \text{'Early Growth Wave (2016-2020)'} & \text{if } 2016 \le \text{model\_year} \le 2020 \\ \text{'Mass Market Wave (2021+)'} & \text{if } \text{model\_year} \ge 2021 \end{cases}$$
