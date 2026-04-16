# Project Notes: Rockfall Countermeasure Candidate Screening

## 1) Project Summary (Plain Language)
This project is a desk-based GIS screening exercise to identify places where rockfall countermeasures may be needed in Oita City and Usuki City, Japan.

The workflow is intentionally practical and reproducible:
1. Use existing sediment disaster warning area data (steep slope failure) as a first filter.
2. Narrow candidates based on proximity to roads and exposed assets.
3. Perform manual visual checks using aerial imagery and Street View.
4. Keep only locations where visible conditions support concern.

The output is a shortlist of three candidate sites plus one rejected example that shows why GIS-only filtering is not enough.

---

## 2) Why This Theme Was Chosen
The theme focuses on a real planning problem: many locations can look risky on a map, but only some are practical priorities when you check actual site conditions.

This project demonstrates a decision-support workflow rather than a new algorithm. That makes it suitable for portfolio review because it shows how to connect GIS analysis with practical judgment and documented screening logic.

---

## 3) Why Oita City and Usuki City Were Selected
Oita City and Usuki City were defined as the project scope from the start. Within that scope, the workflow produced one final candidate in Oita and two in Usuki.

For interview discussion, the key point is that both cities were handled with the same screening logic, which helps show reproducibility across multiple municipalities.

---

## 4) Why Use Sediment Disaster Warning Area Data (Not DEM-Derived Slope Polygons)
Primary screening used existing sediment disaster warning area data for steep slope failure, not DEM-derived slope polygons.

Why this choice is practical in this project:
- It reflects a realistic workflow where pre-assessed hazard-zone data already exists.
- It supports quick first-pass screening before deeper investigation.
- It keeps the process transparent and repeatable for preliminary prioritization.

This does **not** mean DEM-based analysis is unnecessary; it means this project prioritized an immediately usable first-stage method.

---

## 5) Primary Screening Workflow (Detailed)
Primary screening is the broad filter.

### Inputs
- Existing warning area data for steep slope failure
- Road network context

### Steps
1. Identify polygons/areas corresponding to steep slope failure warning zones.
2. Focus on zones with nearby road exposure and potential human/infrastructure impact.
3. Treat overlapping/high-impact areas as initial candidates for secondary review.

### Output of this stage
A set of preliminary candidates that are spatially plausible but not yet validated by visible slope condition.

---

## 6) Secondary Screening Workflow (Detailed)
Secondary screening is the quality-control step.

### Inputs
- Aerial imagery
- Street View
- QGIS evidence views

### Visual checks applied
- Is there visible deterioration (cracks, detachment, damaged protective structures)?
- Is there a visible rockfall source or unstable exposure?
- How close is the slope/wall to houses, roads, or evacuation routes?
- If failure occurs, is the likely consequence operationally important (e.g., route blockage)?

### Decision rule
Keep sites where both spatial context **and** visible condition indicate meaningful risk exposure. Exclude sites that are only map-flagged but lack visible supporting evidence.

---

## 7) Why the Three Selected Sites Were Chosen
### OITA-01
Selected because a steep slope is close to houses, with a deteriorated stone guard and mesh detached from supports.

### USUKI-01
Selected because a stone wall sits near an evacuation route in a designated evacuation area, and collapse could obstruct evacuation movement.

### USUKI-02
Selected because a deteriorated mortar slope with cracks and vegetation growth faces high-traffic Route 21.

Across all three, selection is based on the combination of exposure and visible condition, not map overlap alone.

---

## 8) Why the Rejected Example Was Excluded
### REJECTED-01
This location passed primary map-based filtering but was excluded after visual review.

Reason for exclusion:
- Slope is vegetation-covered.
- No visible rockfall source.
- No visible unstable rock exposure or detachment surface.

This is an important example because it shows a false positive from first-pass GIS screening.

---

## 9) Why Visual Inspection Was Essential
Map-based screening is efficient for narrowing search areas, but key instability signals are often visible only in imagery.

Without visual review, the workflow would keep candidates that do not show observable instability and might miss condition-based urgency differences between sites.

In this project, visual inspection is what converts a broad hazard map filter into a practical shortlist.

---

## 10) Practical Limitations of Desk-Based Screening
This project is preliminary by design.

Important limitations:
- No field verification was performed.
- Subsurface condition, detailed structural condition, and geotechnical parameters are not confirmed.
- Outputs should not be treated as final engineering decisions.

Any implementation decision requires field investigation and engineering review.

---

## 11) How This Workflow Supports Real-World Decisions
This workflow can support early-stage municipal or asset-management decisions by:
- Providing a transparent, repeatable first-pass prioritization process.
- Helping teams explain why certain sites are advanced and others are dropped.
- Reducing time spent on non-promising locations before field visits.

Practical use case: build a defensible shortlist for site inspection planning and resource allocation.

---

## 12) Possible Future Extensions
Future improvements can expand capability while keeping the same decision logic.

### Python / automation
- Standardize candidate scoring templates.
- Automate table generation and reporting from screening outputs.
- Build repeatable pipelines for multi-city updates.

### DEM-based supplemental analysis
- Add DEM-derived terrain metrics as a **supplementary** layer for comparison.
- Use DEM outputs to prioritize where visual checks should be concentrated.
- Compare warning-area-based and DEM-based signals to improve confidence.

The key principle is to keep automated outputs interpretable and tied to practical decision needs.
