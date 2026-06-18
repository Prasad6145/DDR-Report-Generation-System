from docx import Document
from docx.shared import Inches
import os
from datetime import datetime

def create_report(ddr_data):

    doc = Document()

    doc.add_heading(
        "Detailed Diagnostic Report",
        level=1
    )

    doc.add_heading(
        "1. Property Issue Summary",
        level=2
    )

    doc.add_paragraph(
        ddr_data["property_issue_summary"]
    )

    doc.add_heading(
        "2. Area-wise Observations",
        level=2
    )

    # ADD HERE
    image_mapping = {
        "Hall":
            "../output/images/inspection/page_11.png",

        "Common Bedroom":
            "../output/images/inspection/page_12.png",

        "Master Bedroom":
            "../output/images/inspection/page_13.png",

        "Kitchen":
            "../output/images/inspection/page_14.png",

        "Parking":
            "../output/images/inspection/page_17.png",

        "Common Bathroom":
            "../output/images/inspection/page_18.png"
    }
    
    thermal_mapping = {
        "Hall":
            "../output/images/thermal/page_1_3.jpeg",

        "Common Bedroom":
            "../output/images/thermal/page_1_9.jpeg",

        "Master Bedroom":
            "../output/images/thermal/page_1_15.jpeg",

        "Kitchen":
            "../output/images/thermal/page_1_21.jpeg",

        "Parking":
            "../output/images/thermal/page_1_27.jpeg",

        "Common Bathroom":
            "../output/images/thermal/page_1_33.jpeg"
    }

    for obs in ddr_data[
        "area_wise_observations"
    ]:

        doc.add_heading(
            obs["area"],
            level=3
        )

        doc.add_paragraph(
            f"Observation: {obs['observation']}"
        )

        doc.add_paragraph(
            f"Root Cause: {obs['root_cause']}"
        )

        doc.add_paragraph(
            f"Severity Assessment: {obs['severity']}"
        )

        doc.add_paragraph(
            f"Recommended Action: {obs.get('recommendation', 'Not Available')}"
        )

        inspection_img = image_mapping.get(
            obs["area"]
        )

        if (
            inspection_img
            and
            os.path.exists(inspection_img)
        ):

            doc.add_picture(
                inspection_img,
                width=Inches(3)
            )

            doc.add_paragraph(
                f"Figure: Inspection image for {obs['area']}"
            )

        else:

            doc.add_paragraph(
                "Inspection Image: Not Available"
            )
        thermal_img = thermal_mapping.get(
            obs["area"]
        )

        if (
            thermal_img
            and
            os.path.exists(thermal_img)
        ):

            doc.add_picture(
                thermal_img,
                width=Inches(3)
            )

            doc.add_paragraph(
                f"Figure: Thermal image for {obs['area']}"
            )

        else:

            doc.add_paragraph(
                "Thermal Image: Not Available"
            )
        doc.add_paragraph("")
    doc.add_heading(
        "3. Additional Notes",
        level=2
    )

    doc.add_paragraph(
        ddr_data.get(
            "additional_notes",
            "Not Available"
        )
    )

    thermal = ddr_data.get(
        "thermal_summary",
        {}
    )

    doc.add_paragraph(
        f"Total Thermal Images: "
        f"{thermal.get('total_images', 'NA')}"
    )

    doc.add_paragraph(
        f"Maximum Hotspot: "
        f"{thermal.get('max_hotspot', 'NA')} °C"
    )

    doc.add_paragraph(
        f"Minimum Coldspot: "
        f"{thermal.get('min_coldspot', 'NA')} °C"
    )

    doc.add_paragraph(
        f"Average Hotspot: "
        f"{thermal.get('average_hotspot', 'NA')} °C"
    )

    doc.add_heading(
        "4. Missing or Unclear Information",
        level=2
    )

    doc.add_paragraph(
        ddr_data.get(
            "missing_information",
            "Not Available"
        )
    )
    

    output_file = (
        "../output/DDR_Report_"
        + datetime.now().strftime("%Y%m%d_%H%M%S")
        + ".docx"
    )

    doc.save(output_file)

    print(f"Report saved: {output_file}")
    print("=" * 80)
    print("DDR REPORT GENERATED SUCCESSFULLY")
    print(f"Saved To: {output_file}")
    print("=" * 80)