import re


def extract_thermal_data(pages):

    findings = []

    for page in pages:

        text = page["text"]

        hotspot = re.search(
            r"Hotspot\s*:\s*([\d\.]+)",
            text
        )

        coldspot = re.search(
            r"Coldspot\s*:\s*([\d\.]+)",
            text
        )

        image = re.search(
            r"Thermal image\s*:\s*([A-Za-z0-9\._]+)",
            text
        )

        findings.append(
            {
                "page": page["page"],
                "hotspot":
                    float(hotspot.group(1))
                    if hotspot else None,

                "coldspot":
                    float(coldspot.group(1))
                    if coldspot else None,

                "image":
                    image.group(1)
                    if image else None
            }
        )

    return findings