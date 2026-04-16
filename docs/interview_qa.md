# Interview Q&A: Rockfall Screening Project (AI / Data Engineer Focus)

This document prepares concise, practical answers for technical interviews.

- Project type: desk-based GIS screening workflow
- Scope: Oita City and Usuki City, Japan
- Output: 3 selected candidate sites + 1 rejected example
- Important caveat: field verification is required before any final implementation decision

---

## 1) Project Overview

### Q1. Can you explain this project in simple terms?
**Answer:**
I built a reproducible two-stage screening workflow to identify potential rockfall countermeasure sites in Oita and Usuki. First, I filtered by existing steep-slope warning areas and road proximity in GIS. Then I manually reviewed shortlisted sites with aerial imagery and Street View to remove false positives. The result was three selected candidates and one documented rejection.

**30-second version:**
It’s a desk-based decision-support workflow: GIS for broad filtering, visual review for quality control, and a transparent shortlist for field investigation.

### Q2. What was the final output of the project?
**Answer:**
A practical shortlist of three candidate sites (OITA-01, USUKI-01, USUKI-02), one rejected example (REJECTED-01), supporting maps/images, and documented reasoning for each decision.

**30-second version:**
The deliverable is not a design—it’s a traceable shortlist with evidence and rationale.

### Q3. What makes this project reproducible?
**Answer:**
The workflow is explicit: defined input data, fixed screening stages, clear visual criteria, and documented selected/rejected reasoning. Someone else can apply the same process to another municipality.

**30-second version:**
Reproducibility comes from a clear pipeline and decision rules, not ad hoc judgment.

---

## 2) Why This Topic

### Q4. Why did you choose rockfall screening as a portfolio topic?
**Answer:**
It is a good example of real-world decision support where spatial data alone is not enough. It lets me demonstrate structured filtering, evidence-based prioritization, and transparent trade-offs—skills that transfer directly to data engineering and AI workflows.

**30-second version:**
I chose it because it shows practical data-to-decision thinking, not just model building.

### Q5. What problem does this project solve?
**Answer:**
It reduces ambiguity in early-stage site prioritization. Instead of informal selection, it creates a documented process for narrowing many possible locations into a manageable field-inspection shortlist.

**30-second version:**
It turns broad hazard context into an actionable, explainable shortlist.

---

## 3) Why This Region

### Q6. Why Oita City and Usuki City?
**Answer:**
They were the defined project scope and were processed with the same workflow, which is important for demonstrating consistency across municipalities rather than building a one-off case.

**30-second version:**
I used two cities to show the method is transferable, not site-specific.

### Q7. How would your approach change for another city?
**Answer:**
The core logic would stay the same—hazard-area filter, exposure proximity, then visual validation. Only local data sources and operational context would change.

**30-second version:**
Same pipeline, different local inputs.

---

## 4) Data Selection

### Q8. What data did you use?
**Answer:**
I used existing sediment disaster warning areas for steep slope failure, road context, aerial imagery, and Street View. QGIS handled spatial review and Python supported output organization.

**30-second version:**
Warning-area data + road exposure + imagery for manual validation.

### Q9. Why did you keep the data stack simple?
**Answer:**
This was an early-stage screening workflow. A simpler stack improved transparency, made assumptions easier to explain, and kept the process practical for repeat use.

**30-second version:**
Simple inputs made the workflow easier to audit and reuse.

---

## 5) Screening Methodology

### Q10. What are the two screening stages?
**Answer:**
Stage 1 (primary): GIS filtering using steep-slope warning areas and road/exposure proximity.
Stage 2 (secondary): manual visual inspection of shortlisted sites using aerial imagery and Street View.

**30-second version:**
Stage 1 finds plausible candidates; Stage 2 removes weak candidates.

### Q11. What was your decision rule for final selection?
**Answer:**
A site needed both spatial relevance (hazard/exposure context) and visible condition evidence (e.g., deterioration, instability indicators, consequence risk). If visual evidence was weak, the site was excluded.

**30-second version:**
Map overlap alone was not enough; visible evidence was required.

### Q12. How did you handle false positives?
**Answer:**
By explicitly documenting rejected cases after visual review. REJECTED-01 is a concrete example of a site that passed GIS filtering but lacked visible instability evidence.

**30-second version:**
Secondary screening was the false-positive control step.

---

## 6) Why Warning Area Data Instead of DEM

### Q13. Why not start with DEM-derived slope polygons?
**Answer:**
For this portfolio scope, I prioritized a practical first-pass workflow using existing warning-area data that is already used operationally. It accelerates screening and keeps the process straightforward.

**30-second version:**
I chose the most immediately usable hazard input for a reproducible first pass.

### Q14. Does that mean DEM is unnecessary?
**Answer:**
No. DEM-based analysis is a useful extension. In this project, it was treated as a future supplementary layer rather than the primary entry point.

**30-second version:**
DEM is valuable, but this project focused on a pragmatic baseline workflow.

---

## 7) Why Visual Inspection Was Necessary

### Q15. Why was visual inspection essential?
**Answer:**
Critical indicators—like visible deterioration, detached protective elements, or lack of any clear rockfall source—are difficult to infer from polygon overlays alone. Visual review improved decision quality.

**30-second version:**
Images provided condition evidence that GIS layers alone could not.

### Q16. Isn’t visual review subjective?
**Answer:**
It can be, so I used explicit criteria and documented rationale for each outcome. The goal was not to remove judgment completely, but to structure it and make it auditable.

**30-second version:**
I reduced subjectivity by using consistent criteria and written evidence.

---

## 8) Why the Selected Sites Were Chosen

### Q17. Why was OITA-01 selected?
**Answer:**
It is a steep slope near houses with deteriorated existing protection: a degraded stone guard and detached mesh support. That combination indicates meaningful exposure and condition concern.

**30-second version:**
Close to residences plus visible protection failure made it a priority candidate.

### Q18. Why was USUKI-01 selected?
**Answer:**
It is a stone wall near an evacuation route in a designated evacuation area. If collapse occurs, evacuation movement could be obstructed, so consequence risk is high.

**30-second version:**
Its importance comes from potential evacuation-route blockage.

### Q19. Why was USUKI-02 selected?
**Answer:**
The slope shows deteriorated mortar, cracks, and vegetation growth and faces high-traffic Route 21, combining visible condition issues with high exposure.

**30-second version:**
Visible deterioration plus traffic exposure justified selection.

---

## 9) Why the Rejected Example Was Excluded

### Q20. Why was REJECTED-01 excluded?
**Answer:**
Although it passed primary GIS filtering, visual review found a vegetation-covered slope with no clear rockfall source, unstable rock exposure, or detachment surface.

**30-second version:**
It looked risky on the map but lacked visible evidence, so it was dropped.

---

## 10) Limitations

### Q21. What are the main limitations?
**Answer:**
This is desk-based screening only. There is no field verification, no geotechnical confirmation, and no final engineering design decision. The output is a preliminary shortlist.

**30-second version:**
It supports prioritization, not final implementation decisions.

### Q22. How would you communicate these limitations to stakeholders?
**Answer:**
I would state clearly that the workflow is an early-stage filter and that field investigation is mandatory before budgeting, design, or construction decisions.

**30-second version:**
Use the shortlist for inspection planning, not as final approval evidence.

---

## 11) How Python Was or Could Be Used

### Q23. Where does Python fit in this project?
**Answer:**
In this repository, Python is used for organizing outputs and generating summary tables. It can also support repeatable reporting and multi-city reruns.

**30-second version:**
Python handled structured outputs and can scale the reporting pipeline.

### Q24. What automation would you add next?
**Answer:**
I would automate candidate table generation, standardize decision templates, and package the workflow into repeatable scripts for periodic updates and consistent documentation.

**30-second version:**
Automate the repeatable parts while keeping human visual validation in the loop.

---

## 12) Relevance to AI / Data Engineering Roles

### Q25. How is this relevant to AI/data engineering if it’s a GIS project?
**Answer:**
The core skill is designing a reliable decision pipeline: selecting appropriate inputs, applying staged filtering, controlling false positives, documenting rationale, and producing reproducible outputs. Those are core data engineering competencies.

**30-second version:**
This project demonstrates pipeline design, data-driven decisions, and traceability.

### Q26. What AI extension could be realistic here?
**Answer:**
A practical AI extension would be assistive, not fully autonomous—for example, ranking imagery by likely deterioration cues for reviewer triage, while keeping final decisions human-reviewed and field-verified.

**30-second version:**
Use AI to prioritize review effort, not to replace engineering judgment.

### Q27. What did this project teach you about production-minded analytics?
**Answer:**
That useful systems balance rigor and practicality. A transparent workflow with clear limitations is often more valuable than a complex method that is hard to explain or operationalize.

**30-second version:**
Operational clarity and auditability matter as much as technical sophistication.

---

## Quick Closing Answer (Use at end of interview)
If I summarize this project in one line: I built a reproducible, evidence-based screening workflow that turns broad hazard data into a practical field-inspection shortlist, while clearly documenting uncertainty and decision limits.
