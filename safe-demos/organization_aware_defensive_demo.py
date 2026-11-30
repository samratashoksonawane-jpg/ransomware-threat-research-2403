
"""
Organization-Aware Defensive Analysis Demonstration

Purpose:
Prioritize synthetic organizational assets using
business criticality and simulated security alerts.

This is a rule-based risk-scoring demonstration.
It does not access real organizations or systems.
"""

# Synthetic organizational assets and security events
ASSETS = [
    {
        "id": "ASSET-001",
        "name": "Finance Application",
        "department": "Finance",
        "criticality": "Critical",
        "alert": "Unexpected privileged account access"
    },
    {
        "id": "ASSET-002",
        "name": "Customer Portal",
        "department": "Customer Support",
        "criticality": "High",
        "alert": "Unusual outbound connection"
    },
    {
        "id": "ASSET-003",
        "name": "HR Test Environment",
        "department": "Human Resources",
        "criticality": "Low",
        "alert": "Routine scheduled maintenance"
    },
    {
        "id": "ASSET-004",
        "name": "Backup Server",
        "department": "IT",
        "criticality": "Critical",
        "alert": "Unexpected backup configuration change"
    }
]

# Illustrative business-criticality scores
CRITICALITY_SCORES = {
    "Critical": 3,
    "High": 2,
    "Medium": 1,
    "Low": 0
}

# Illustrative security-alert scores
ALERT_SCORES = {
    "Unexpected privileged account access": 3,
    "Unusual outbound connection": 2,
    "Routine scheduled maintenance": 0,
    "Unexpected backup configuration change": 3
}


def calculate_risk(asset):
    """Calculate a simple illustrative risk score."""

    criticality = asset["criticality"]
    alert = asset["alert"]

    if criticality not in CRITICALITY_SCORES:
        raise ValueError(f"Unknown criticality: {criticality}")

    if alert not in ALERT_SCORES:
        raise ValueError(f"Unknown alert: {alert}")

    asset_score = CRITICALITY_SCORES[criticality]
    alert_score = ALERT_SCORES[alert]

    total_score = asset_score + alert_score

    if total_score >= 5:
        priority = "HIGH"
    elif total_score >= 3:
        priority = "MEDIUM"
    else:
        priority = "LOW"

    return total_score, priority


def main():
    print("=" * 65)
    print("ORGANIZATION-AWARE DEFENSIVE RISK ANALYSIS")
    print("=" * 65)

    for asset in ASSETS:
        score, priority = calculate_risk(asset)

        print(f"\nAsset ID: {asset['id']}")
        print(f"Asset: {asset['name']}")
        print(f"Department: {asset['department']}")
        print(f"Business Criticality: {asset['criticality']}")
        print(f"Security Alert: {asset['alert']}")
        print(f"Risk Score: {score}")
        print(f"Investigation Priority: {priority}")

    print("\n" + "=" * 65)
    print("Analysis completed using synthetic organizational data.")
    print("No AI model or real organizational information was used.")
    print("=" * 65)


if __name__ == "__main__":
    main()
