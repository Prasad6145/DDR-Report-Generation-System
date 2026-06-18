from severity_engine import calculate_severity
from root_cause_engine import root_cause
from recommendation_engine import generate_recommendation

def generate_ddr(
        inspection_json,
        thermal_json):

    observations = []

    for item in inspection_json["observations"]:

        observations.append({
            "area": item["area"],
            "observation": item["observation"],
            "severity": calculate_severity(
                item["observation"]
            ),
            "root_cause": root_cause(
                item["observation"]
            ),
            "recommendation":
                generate_recommendation(
                    item["observation"]
                )
        })

    max_hotspot = max(
        item["hotspot"]
        for item in thermal_json
    )

    min_coldspot = min(
        item["coldspot"]
        for item in thermal_json
    )

    avg_hotspot = round(
        sum(
            item["hotspot"]
            for item in thermal_json
        ) / len(thermal_json),
        2
    )

    return {
        "property_issue_summary":
            "Multiple moisture related issues observed across the inspected property.",

        "area_wise_observations":
            observations,

        "thermal_summary": {
            "total_images": len(thermal_json),
            "max_hotspot": max_hotspot,
            "min_coldspot": min_coldspot,
            "average_hotspot": avg_hotspot
        },

        "additional_notes":
            (
                f"A total of {len(thermal_json)} thermal images "
                f"were analysed. Maximum hotspot observed "
                f"was {max_hotspot}°C and minimum coldspot "
                f"was {min_coldspot}°C."
            ),

        "missing_information":
            (
                "Direct mapping between thermal images "
                "and individual room observations was "
                "not available in the provided documents."
            )
    }