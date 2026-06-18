def correlate_findings(
        inspection_data,
        thermal_data):

    thermal_summary = {
        "total_images": len(thermal_data),
        "max_hotspot":
            max(x["hotspot"] for x in thermal_data),
        "min_coldspot":
            min(x["coldspot"] for x in thermal_data),
        "avg_hotspot":
            round(
                sum(
                    x["hotspot"]
                    for x in thermal_data
                ) / len(thermal_data),
                2
            )
    }

    return {
        "inspection_findings":
            inspection_data["observations"],

        "thermal_summary":
            thermal_summary
    }