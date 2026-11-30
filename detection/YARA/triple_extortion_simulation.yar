
rule Triple_Extortion_Simulation_Marker
{
    meta:
        description = "Detects synthetic triple-extortion research markers"
        author = "Samrat Ashok Sonawane"
        student_id = "2403"
        classification = "simulation_only"

    strings:
        $marker = "TRIPLE_EXTORTION_SIMULATION_001" ascii
        $notice = "SIMULATED_TRIPLE_EXTORTION_NOTICE" ascii
        $service = "SYNTHETIC_SERVICE_DISRUPTION" ascii

    condition:
        any of them
}
