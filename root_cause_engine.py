def root_cause(observation):

    text = observation.lower()

    if "tile" in text:
        return (
            "Water ingress through tile joints"
        )

    if "leakage" in text:
        return (
            "Possible plumbing leakage"
        )

    if "crack" in text:
        return (
            "External water penetration"
        )

    if "dampness" in text:
        return (
            "Moisture intrusion"
        )

    return "Not Available"