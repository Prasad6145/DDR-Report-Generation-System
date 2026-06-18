def generate_recommendation(observation):

    text = observation.lower()

    if "dampness" in text:
        return (
            "Inspect the moisture source and repair affected surfaces."
        )

    if "leakage" in text:
        return (
            "Investigate plumbing systems and repair leakage."
        )

    if "efflorescence" in text:
        return (
            "Remove deposits and prevent further water ingress."
        )

    if "crack" in text:
        return (
            "Seal cracks and inspect structural condition."
        )

    return "Further inspection recommended."