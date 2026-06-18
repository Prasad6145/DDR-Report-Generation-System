def detect_conflicts(
        inspection_json):

    conflicts = []

    observations = [
        x["observation"].lower()
        for x in inspection_json["observations"]
    ]

    if (
        "ceiling leakage" in str(observations)
        and
        "no issue" in str(observations)
    ):
        conflicts.append(
            "Conflicting observations found."
        )

    return conflicts