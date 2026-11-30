
"""
Triple-Extortion Defensive Analysis Demonstration

Purpose:
Classify synthetic security events across three
potential pressure categories.

This is a rule-based defensive simulation.
No real systems, networks, or files are accessed.
"""

import re

# Synthetic security incident descriptions
SYNTHETIC_EVENTS = [
    {
        "id": "EVENT-001",
        "description": (
            "Unusual simulated file encryption activity detected."
        )
    },
    {
        "id": "EVENT-002",
        "description": (
            "Synthetic confidential data exposure alert."
        )
    },
    {
        "id": "EVENT-003",
        "description": (
            "Simulated service availability disruption alert."
        )
    },
    {
        "id": "EVENT-004",
        "description": (
            "Routine system maintenance completed successfully."
        )
    },
    {
        "id": "EVENT-005",
        "description": (
            "Synthetic file encryption, data exposure, "
            "and service disruption alerts detected."
        )
    }
]

# Defensive indicators for the three pressure categories
INDICATORS = {
    "Ransomware Encryption Activity": [
        r"file encryption",
        r"encrypted files",
        r"encryption activity"
    ],
    "Potential Data Exposure": [
        r"data exposure",
        r"confidential data",
        r"unauthorized data access"
    ],
    "Service Availability Pressure": [
        r"service disruption",
        r"availability disruption",
        r"service unavailable"
    ]
}


def classify_event(description):
    """Identify predefined indicators in synthetic events."""
    results = []

    for category, patterns in INDICATORS.items():
        for pattern in patterns:
            if re.search(pattern, description, re.IGNORECASE):
                results.append(category)
                break

    return results


def determine_priority(indicators):
    """Assign an investigation priority based on matched categories."""
    if len(indicators) == 3:
        return "HIGH - All three categories identified"

    if len(indicators) == 2:
        return "HIGH - Multiple categories identified"

    if len(indicators) == 1:
        return "REVIEW - One category identified"

    return "INFORMATIONAL - No predefined match"


def main():
    print("=" * 60)
    print("TRIPLE-EXTORTION DEFENSIVE ANALYSIS")
    print("=" * 60)

    for event in SYNTHETIC_EVENTS:
        indicators = classify_event(event["description"])

        print(f"\nEvent ID: {event['id']}")
        print(f"Description: {event['description']}")

        if indicators:
            print("Classification: MATCH")
            print("Detected categories:")

            for indicator in indicators:
                print(f"  - {indicator}")
        else:
            print("Classification: NO MATCH")

        print(f"Priority: {determine_priority(indicators)}")

    print("\n" + "=" * 60)
    print("Analysis completed using synthetic data only.")
    print("No AI model, malware, or network attack was used.")
    print("=" * 60)


if __name__ == "__main__":
    main()
