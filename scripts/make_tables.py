from pathlib import Path
import pandas as pd

BASE_DIR = Path(__file__).resolve().parent.parent
DATA_DIR = BASE_DIR / "data"
OUTPUT_DIR = BASE_DIR / "outputs"

DATA_DIR.mkdir(exist_ok=True)
OUTPUT_DIR.mkdir(exist_ok=True)

# 最終候補地一覧
candidates = pd.DataFrame([
    {
        "candidate_id": "OITA-01",
        "city": "Oita",
        "location_name": "Site A",
        "protected_target": "Residential area",
        "key_risk": "Deteriorated stone guard near houses",
        "reason_summary": "Existing stone guard is severely deteriorated and mesh has detached from supports.",
        "overall_rank": "A",
        "image_map": "images/oita_01_map.png",
        "image_aerial": "images/oita_01_aerial.png",
        "image_streetview": "images/oita_01_streetview.png",
    },
    {
        "candidate_id": "USUKI-01",
        "city": "Usuki",
        "location_name": "Site B",
        "protected_target": "Evacuation route",
        "key_risk": "Possible blockage of evacuation route by stone wall collapse",
        "reason_summary": "Stone wall near evacuation route in a designated evacuation area.",
        "overall_rank": "A",
        "image_map": "images/usuki_01_map.png",
        "image_aerial": "images/usuki_01_aerial.png",
        "image_streetview": "images/usuki_01_streetview.png",
    },
    {
        "candidate_id": "USUKI-02",
        "city": "Usuki",
        "location_name": "Site C",
        "protected_target": "High-traffic road",
        "key_risk": "Cracked mortar slope facing Route 21",
        "reason_summary": "Deteriorated mortar with cracks and vegetation growth suggests detachment risk.",
        "overall_rank": "A",
        "image_map": "images/usuki_02_map.png",
        "image_aerial": "images/usuki_02_aerial.png",
        "image_streetview": "images/usuki_02_streetview.png",
    },
])

# 市ごとのサマリ
summary = pd.DataFrame([
    {
        "city": "Oita",
        "primary_screening_tiles_checked": "",
        "secondary_screening_sites_checked": "",
        "final_candidates": 1,
        "notes": "One final candidate selected after visual inspection.",
    },
    {
        "city": "Usuki",
        "primary_screening_tiles_checked": "",
        "secondary_screening_sites_checked": "",
        "final_candidates": 2,
        "notes": "Two final candidates selected after visual inspection.",
    },
])

# CSV保存
candidates.to_csv(DATA_DIR / "final_candidates.csv", index=False, encoding="utf-8-sig")
summary.to_csv(DATA_DIR / "screening_summary.csv", index=False, encoding="utf-8-sig")

# README貼り付け用Markdown表
candidate_table_md = candidates[
    ["candidate_id", "city", "protected_target", "key_risk", "overall_rank"]
].to_markdown(index=False)

summary_table_md = summary.to_markdown(index=False)

(OUTPUT_DIR / "candidate_table.md").write_text(candidate_table_md, encoding="utf-8")
(OUTPUT_DIR / "summary_table.md").write_text(summary_table_md, encoding="utf-8")

print("Created:")
print(DATA_DIR / "final_candidates.csv")
print(DATA_DIR / "screening_summary.csv")
print(OUTPUT_DIR / "candidate_table.md")
print(OUTPUT_DIR / "summary_table.md")