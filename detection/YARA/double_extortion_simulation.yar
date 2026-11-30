
rule Double_Extortion_Simulation_Marker
{
    meta:
        description = "Detects a synthetic double-extortion research marker"
        author = "Samrat Ashok Sonawane"
        student_id = "2403"
        classification = "simulation_only"

    strings:
        $marker = "DOUBLE_EXTORTION_SIMULATION_001" ascii
        $notice = "SIMULATED_EXTORTION_NOTICE" ascii

    condition:
        any of them
}
