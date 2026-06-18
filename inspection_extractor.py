import re
import json


def extract_inspection_observations(summary_text):

    observations = []

    patterns = [
        r"Observed dampness at the skirting level\s+of Hall",
        r"Observed dampness at the skirting level\s+of the Common Bedroom",
        r"Observed dampness at the skirting level\s+of Master Bedroom",
        r"Observed dampness at the skirting level\s+of Kitchen",
        r"Observed dampness & efflorescence on\s+the wall surface of Master Bedroom",
        r"Observed leakage at the Parking ceiling",
        r"Observed mild dampness at the ceiling of\s+Common Bathroom",
        r"Observed cracks on the External wall",
        r"Observed plumbing issue",
        r"Observed gaps between the tile joints"
    ]

    for pattern in patterns:

        if re.search(pattern, summary_text, re.IGNORECASE):

            observations.append(
                {
                    "observation": pattern.replace(
                        r"\s+", " "
                    )
                }
            )

    return observations