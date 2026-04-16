# Rockfall Countermeasure Candidate Screening (Oita City & Usuki City, Japan)

## Project Summary
This portfolio project demonstrates a practical, reproducible desk-based workflow to screen candidate locations for rockfall countermeasures in Oita City and Usuki City, Japan.

The workflow combines:
- Existing sediment disaster warning areas for **steep slope failure**
- Road proximity screening in GIS
- Manual secondary screening using aerial imagery and Street View

This process identified three candidate sites and one rejected example, showing both the value and the limits of GIS-first screening.

---

## Why This Project Matters
Rockfall risk screening is often done manually and can become inconsistent when priorities are not clearly documented. This project focuses on creating a transparent decision process that can be reviewed, explained, and repeated.

---

## Scope and Objective
- **Target area:** Oita City and Usuki City, Japan
- **Objective:** Identify and prioritize candidate locations for potential rockfall countermeasures
- **Positioning:** Preliminary screening support for decision-making (not final design or construction planning)

---

## Data and Tools
### Data
- Sediment disaster warning area data (steep slope failure)
- Road network data
- Aerial imagery (via QGIS base maps)
- Google Street View imagery

### Tools
- QGIS (spatial screening and map review)
- Python (table/output organization)

---

## Screening Workflow
### 1) Primary screening (GIS)
Primary screening used **existing sediment disaster warning areas for steep slope failure** (not DEM-derived slope polygons).

Steps:
1. Extract warning areas relevant to steep slope failure
2. Screen for proximity to roads and surrounding exposed assets
3. Flag overlapping/high-impact areas as initial candidates

### 2) Secondary screening (visual)
Secondary screening was conducted manually using aerial imagery and Street View.

Visual checks focused on:
- Visible instability indicators (cracks, detachment, exposed rock, deterioration)
- Proximity to houses, roads, and evacuation-related routes
- Condition of existing protective structures
- Likely consequence if slope/rockfall failure occurs

---

## Results at a Glance
### Final selected candidates
| ID | City | Selection rationale (summary) |
|---|---|---|
| OITA-01 | Oita | Steep slope near houses; deteriorated stone guard; mesh detached from supports |
| USUKI-01 | Usuki | Stone wall near evacuation route in a designated evacuation area; collapse could obstruct evacuation |
| USUKI-02 | Usuki | Deteriorated mortar slope (cracks + vegetation growth) facing high-traffic Route 21 |

### Rejected example
| ID | Decision | Rejection rationale (summary) |
|---|---|---|
| REJECTED-01 | Rejected after secondary screening | Vegetation-covered slope with no visible rockfall source, unstable rock exposure, or detachment surface |

---

## Site Evidence
Each site includes four views: **Map / Aerial / QGIS evidence / Street View**.

### OITA-01 (Selected)
![OITA-01 Map](images/oita_01_map.png)
![OITA-01 Aerial](images/oita_001_aerial.png)
![OITA-01 QGIS Evidence](images/oita_001_steep.png)
![OITA-01 Street View](images/oita_01_streetview.png)

**Why selected:**
- Steep slope close to residential houses
- Existing stone guard appears deteriorated
- Protective mesh appears detached from supports

### USUKI-01 (Selected)
![USUKI-01 Map](images/usuki_01_map.png)
![USUKI-01 Aerial](images/usuki_001_aerial.png)
![USUKI-01 QGIS Evidence](images/usuki_001_steep.png)
![USUKI-01 Street View](images/usuki_01_streetview.png)

**Why selected:**
- Stone wall located near an evacuation route
- Area is designated for evacuation use
- Wall collapse could obstruct evacuation movement

### USUKI-02 (Selected)
![USUKI-02 Map](images/usuki_02_map.png)
![USUKI-02 Aerial](images/usuki_002_aerial.png)
![USUKI-02 QGIS Evidence](images/usuki_002_steep.png)
![USUKI-02 Street View](images/usuki_02_streetview.png)

**Why selected:**
- Mortar slope shows deterioration
- Cracks and vegetation growth are visible
- Slope faces Route 21, where traffic exposure is high

### REJECTED-01 (Rejected)
![REJECTED-01 Map](images/rejected_01_map.png)
![REJECTED-01 Aerial](images/rejected_001_aerial.png)
![REJECTED-01 QGIS Evidence](images/rejected_001_steep.png)
![REJECTED-01 Street View](images/rejected_01_streetview.png)

**Why rejected after visual screening:**
- Slope is largely vegetation-covered
- No clear rockfall source is visible
- No unstable rock exposure or detachment surface is identifiable

---

## Practical Takeaways
- Existing warning area data is useful for rapid first-pass screening
- Visual secondary review is essential before prioritizing interventions
- A documented two-stage workflow improves reproducibility and decision transparency

---

## Limitations and Next Steps
This is a **desk-based screening project**.

Field investigation is required before any final decision on countermeasure implementation, design, or budgeting.

Potential next steps:
- Field validation of selected sites
- Standardized scoring rubric for secondary visual review
- Semi-automation of repeatable GIS steps
