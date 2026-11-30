
"""
Double-Extortion Defensive Analysis Demonstration

Purpose:
Classify synthetic incident descriptions using
simple defensive text-pattern matching.

This is a rule-based demonstration, not an AI model.
No real messages, private data, or external systems are used.
"""

import re

# Synthetic security incident descriptions
SYNTHETIC_EVENTS = [
    {
        "id": "EVENT-001",
        "description": (
            "Unusual outbound data transfer detected "
            "from a synthetic research environment."
        )
    },
    {
        "id": "EVENT-002",
        "description": (
            "Multiple simulated files reported as encrypted."
        )
    },
    {
        "id": "EVENT-003",
        "description": (
            "Synthetic disclosure threat identified "
            "in a test incident report."
        )
    },
    {
        "id": "EVENT-004",
        "description": (
            "Routine software update completed successfully."
        )
    },
    {
        "id": "EVENT-005",
        "description": (
            "Simulated unauthorized data transfer followed "
            "by a file encryption alert."
        )
    }
]

# Defensive indicators used for classification
INDICATORS = {
    "Possible Data Exfiltration": [
        r"outbound data transfer",
        r"unauthorized data transfer",
        r"data exfiltration"
    ],
    "Possible Encryption Activity": [
        r"files encrypted",
        r"file encryption",
        r"encryption alert"
    ],
    "Possible Disclosure Threat": [
        r"disclosure threat",
        r"threat of disclosure",
        r"data publication threat"
    ]
}


def classify_event(description):
    """Identify synthetic incident indicators."""
    results = []

    for category, patterns in INDICATORS.items():
        for pattern in patterns:
            if re.search(pattern, description, re.IGNORECASE):
                results.append(category)
                break

    return results


def main():
    print("=" * 55)
    print("DOUBLE-EXTORTION DEFENSIVE ANALYSIS")
    print("=" * 55)

    for event in SYNTHETIC_EVENTS:
        indicators = classify_event(event["description"])

        print(f"\nEvent ID: {event['id']}")
        print(f"Description: {event['description']}")

        if indicators:
            print("Classification: SUSPICIOUS")
            print("Detected indicators:")

            for indicator in indicators:
                print(f"  - {indicator}")

            if (
                "Possible Data Exfiltration" in indicators
                and "Possible Encryption Activity" in indicators
            ):
                print("Priority: HIGH - Investigate both impact types")
            else:
                print("Priority: REVIEW - Further investigation required")

        else:
            print("Classification: NO MATCH")
            print("Priority: INFORMATIONAL")

    print("\n" + "=" * 55)
    print("Analysis completed using synthetic data only.")
    print("No AI model or real malware was used.")
    print("=" * 55)


if __name__ == "__main__":
    main()
