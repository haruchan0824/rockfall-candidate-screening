# Rockfall Countermeasure Candidate Screening in Oita and Usuki

## 1. Overview

This project aims to identify candidate locations for rockfall countermeasures in Oita City and Usuki City, Japan.

By combining existing sediment disaster warning area data with road proximity and visual inspection (aerial imagery and Street View), a practical and reproducible screening workflow was developed.

As a result, three candidate sites were identified, along with one representative rejected example to illustrate the limitations of GIS-based screening.

---

## 2. Background

Rockfall hazards pose significant risks to human safety, infrastructure, and evacuation routes.

In practice, identifying candidate locations often relies on manual inspection and experience, which can be time-consuming and subjective.

This project is motivated by real-world challenges in slope protection and infrastructure maintenance, and aims to establish a data-assisted and reproducible screening process that supports decision-making.

---

## 3. Objective

- Develop a practical screening workflow for rockfall-prone areas  
- Prioritize locations where failure would impact people or infrastructure  
- Demonstrate how GIS and visual inspection can be combined effectively  

---

## 4. Workflow

1. Define target areas (Oita City and Usuki City)  
2. Primary screening using sediment disaster warning areas and road proximity  
3. Extract high-priority areas  
4. Secondary screening using aerial imagery and Street View  
5. Final selection of candidate sites  

---

## 5. Data

- Sediment disaster warning areas (steep slope failure)  
- Road network data  
- Aerial imagery (QGIS XYZ tiles)  
- Street View imagery  

---

## 6. Primary Screening

Primary screening was conducted using existing hazard zone data instead of DEM-derived slope analysis.

This reflects practical workflows where pre-assessed hazard information is available.

Steps:
- Extract steep slope hazard zones  
- Identify areas near roads  
- Select overlapping areas as initial candidates  

---

## 7. Secondary Screening

Secondary screening was performed through visual inspection.

Evaluation criteria:

- Slope condition and potential instability  
- Proximity to residential areas or roads  
- Impact on evacuation routes or infrastructure  
- Condition of existing countermeasures  
- Presence of visible hazards (rock exposure, cracks, debris)  

---

## 8. Final Candidate Sites

### Summary

| ID        | City   | Key Risk |
|----------|--------|----------|
| OITA-01  | Oita   | Deteriorated protection near residential area |
| USUKI-01 | Usuki  | Collapse risk affecting evacuation route |
| USUKI-02 | Usuki  | Deteriorated slope facing high-traffic road |

---

## 8.1 Candidate Site: OITA-01

![Map](images/oita_01_map.png)  
![Aerial](images/oita_01_aerial.png)  
![Street View](images/oita_01_streetview.png)

### Key Observations

- Steep slope located close to residential houses  
- Existing stone guard is severely deteriorated  
- Wire mesh has partially detached from support structures  

### Assessment

This site presents a high risk due to the combination of slope proximity and failure of existing countermeasures.  
Immediate inspection and potential reinforcement are recommended.

---

## 8.2 Candidate Site: USUKI-01

![Map](images/usuki_01_map.png)  
![Aerial](images/usuki_01_aerial.png)  
![Street View](images/usuki_01_streetview.png)

### Key Observations

- Located near Usuki Castle ruins within a designated evacuation area  
- Stone wall directly adjacent to evacuation route  
- Collapse could block evacuation path  

### Assessment

This site is critical due to its impact on evacuation safety.  
Protective measures such as resin-based rockfall nets, which have been widely adopted in historical sites like Kumamoto Castle and Kanazawa Castle, may be effective.

---

## 8.3 Candidate Site: USUKI-02

![Map](images/usuki_02_map.png)  
![Aerial](images/usuki_02_aerial.png)  
![Street View](images/usuki_02_streetview.png)

### Key Observations

- Existing mortar coating is deteriorated with visible cracks  
- Vegetation growth indicates potential detachment  
- Located along Route 21, a high-traffic road  

### Assessment

Due to high traffic volume and visible structural deterioration, this site is considered high priority for countermeasure implementation.

---

## 9. Example of Rejected Candidate

![Map](images/rejected_01_map.png)  
![Aerial](images/rejected_01_aerial.png)  
![Street View](images/rejected_01_streetview.png)

### Reason for Initial Selection

- Located within hazard zone  
- Close to road  

### Reason for Rejection

- Slope is fully covered by vegetation  
- No visible rock exposure or unstable features  
- No signs of potential rockfall in Street View  

### Conclusion

Although selected in primary screening, this location was excluded due to lack of observable risk.

This example demonstrates that GIS-based screening alone is insufficient and must be complemented by visual inspection.

---

## 10. Discussion

The results highlight that:

- Hazard zone data is effective for initial screening  
- However, visual inspection is essential for final decision-making  
- Many important factors (e.g., rock exposure, deterioration) cannot be captured in GIS data  

---

## 11. Limitations

This project is based on desk-based analysis.

Field investigation is required before making any final decision regarding countermeasure implementation.

The results should therefore be interpreted as preliminary candidate locations.

---

## 12. Future Work

- Integration with DEM-based analysis  
- Automation of screening workflow using Python  
- Expansion to other regions  

---

## 13. Tools

- QGIS (main analysis)  
- Python (data organization and summary)  