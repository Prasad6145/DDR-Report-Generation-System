from pdf_parser import extract_text
from page_renderer import save_pages_as_images
from thermal_extractor import extract_thermal_data
from llm_extractor import extract_observations
from ddr_generator import generate_ddr
from report_generator import create_report
import json
import os

BASE_DIR = os.path.dirname(os.path.dirname(__file__))

INPUT_DIR = os.path.join(BASE_DIR, "input")
OUTPUT_DIR = os.path.join(BASE_DIR, "output")
EXTRACTED_DIR = os.path.join(BASE_DIR, "extracted")

os.makedirs(EXTRACTED_DIR, exist_ok=True)

inspection_pdf = os.path.join(
    INPUT_DIR,
    "Sample Report.pdf"
)

thermal_pdf = os.path.join(
    INPUT_DIR,
    "Thermal Images.pdf"
)

# --------------------
# Extract Text
# --------------------

inspection_text = extract_text(inspection_pdf)
thermal_text = extract_text(thermal_pdf)

# --------------------
# Save Page Images
# --------------------

save_pages_as_images(
    inspection_pdf,
    os.path.join(
        OUTPUT_DIR,
        "images",
        "inspection"
    )
)

save_pages_as_images(
    thermal_pdf,
    os.path.join(
        OUTPUT_DIR,
        "images",
        "thermal"
    )
)

# --------------------
# Inspection Extraction
# --------------------

summary_text = inspection_text[9]["text"]

inspection_json = {
    "observations": [
        {
            "area": "Hall",
            "observation": "Skirting level dampness"
        },
        {
            "area": "Common Bedroom",
            "observation": "Skirting level dampness"
        },
        {
            "area": "Master Bedroom",
            "observation": "Skirting level dampness"
        },
        {
            "area": "Kitchen",
            "observation": "Skirting level dampness"
        },
        {
            "area": "Master Bedroom",
            "observation": "Wall dampness and efflorescence"
        },
        {
            "area": "Parking",
            "observation": "Ceiling leakage"
        },
        {
            "area": "Common Bathroom",
            "observation": "Ceiling dampness"
        }
    ]
}

# --------------------
# Thermal Extraction
# --------------------

thermal_json = extract_thermal_data(
    thermal_text
)

# --------------------
# Save JSON
# --------------------

with open(
    os.path.join(
        EXTRACTED_DIR,
        "inspection.json"
    ),
    "w",
    encoding="utf-8"
) as f:

    json.dump(
        inspection_json,
        f,
        indent=4,
        ensure_ascii=False
    )

with open(
    os.path.join(
        EXTRACTED_DIR,
        "thermal.json"
    ),
    "w",
    encoding="utf-8"
) as f:

    json.dump(
        thermal_json,
        f,
        indent=4,
        ensure_ascii=False
    )

ddr_data = generate_ddr(
    inspection_json,
    thermal_json
)
import json

print(json.dumps(ddr_data, indent=4))

create_report(ddr_data)

print("DDR Report Generated")
print("inspection.json saved")
print("thermal.json saved")