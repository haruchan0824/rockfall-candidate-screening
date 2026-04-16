# AGENTS.md

## 1) Project Purpose
This repository is a **portfolio project** demonstrating a GIS-based workflow to screen candidate locations for rockfall countermeasures in Oita City and Usuki City, Japan.

The project should be maintained as a **practical, reproducible decision-support workflow** for early-stage screening.

---

## 2) Main Repository Structure
- `README.md`  
  Primary public project summary for reviewers/hiring managers.
- `docs/project_notes.md`  
  Expanded explanation for personal understanding and interview preparation.
- `docs/interview_qa.md`  
  Interview-focused Q&A with concise and 30-second answer variants.
- `images/`  
  Visual evidence assets for selected and rejected sites.
- `data/`  
  CSV outputs and summary records.
- `outputs/`  
  Markdown summary tables.
- `scripts/`  
  Utility scripts used for table/output generation.

---

## 3) How to Treat `README.md`
- Keep it concise, skimmable, and portfolio-friendly.
- Preserve the high-level workflow and decision logic.
- Prioritize clarity for non-specialist technical reviewers (e.g., hiring managers).
- Do not turn README into a long technical report; details belong in `docs/`.
- If editing structure, keep these pillars clear:
  1. Workflow (primary + secondary screening)
  2. Selected vs rejected outcomes
  3. Limitations and field-verification requirement

---

## 4) How to Treat `images/`
- Do not remove, rename, or replace images unless explicitly requested.
- Keep image references in docs aligned with actual filenames in `images/`.
- Each site evidence set is expected to show four perspectives:
  - map
  - aerial
  - QGIS evidence image
  - Street View
- If a filename mismatch is found, fix documentation references (or data references) carefully and consistently.

---

## 5) Core Project Facts That Must Not Be Changed
These points are foundational and must remain consistent across files:
1. This is a portfolio project for GIS-based rockfall countermeasure candidate screening.
2. Primary screening used **existing sediment disaster warning area data for steep slope failure** (not DEM-derived slope polygons).
3. Secondary screening relied on **manual visual review** using aerial imagery and Street View.
4. Final outputs are **preliminary screening results**, not final engineering decisions.
5. Field investigation is required before implementation/design decisions.

If new edits conflict with these facts, revise the edit—not the facts.

---

## 6) Writing Style Guidelines
- Tone: practical, objective, professional, portfolio-oriented.
- Emphasize reproducibility and decision transparency.
- Prefer plain English over heavy jargon.
- Keep claims proportional to evidence.
- Avoid promotional or sales-like language.
- Prefer concise sections, short paragraphs, and scannable bullet points.

---

## 7) Constraints on Factual Accuracy
- Do not invent counts, measurements, field observations, or outcomes.
- Use only information supported by repository files.
- Do not imply field validation has been completed.
- Do not overstate risk certainty or recommend final implementation as if confirmed.
- If uncertainty exists, state it explicitly.

---

## 8) Guidance for Future Edits to Supplementary Docs and Interview Q&A
### For `docs/project_notes.md`
- Keep it more explanatory than README, but still practical.
- Focus on why decisions were made and how workflow steps connect.
- Keep discussion aligned with documented limitations.

### For `docs/interview_qa.md`
- Keep answers concise and interview-usable.
- Include objective reasoning and reproducible logic.
- Preserve the distinction between screening support and final engineering judgment.
- Keep relevance to AI/data engineering centered on:
  - pipeline design
  - reproducibility
  - traceability
  - decision-support framing

---

## Edit Philosophy (Quick Check)
Before finalizing edits, confirm:
- Is the change consistent with core project facts?
- Is wording clear for interview/review contexts?
- Is tone objective and non-promotional?
- Are limitations and field-verification requirements still explicit?
