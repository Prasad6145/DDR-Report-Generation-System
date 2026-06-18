def calculate_severity(observation):

    text = observation.lower()

    if "leakage" in text:
        return "High"

    if "crack" in text:
        return "High"

    if "efflorescence" in text:
        return "Medium"

    if "dampness" in text:
        return "Medium"

    return "Low"