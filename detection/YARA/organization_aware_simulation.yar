
rule Organization_Aware_Simulation_Marker
{
    meta:
        description = "Detects synthetic organizational-awareness research markers"
        author = "Samrat Ashok Sonawane"
        student_id = "2403"
        classification = "simulation_only"

    strings:
        $marker = "ORG_AWARE_SIMULATION_001" ascii
        $asset = "SYNTHETIC_CRITICAL_ASSET" ascii
        $alert = "SIMULATED_ASSET_ACCESS_ALERT" ascii

    condition:
        any of them
}
