
rule RL_Ransomware_Simulation_Marker
{
    meta:
        description = "Detects a synthetic marker used in reinforcement-learning ransomware research demonstrations"
        author = "Samrat Ashok Sonawane"
        student_id = "2403"
        classification = "simulation_only"

    strings:
        $marker = "SIMULATION_RANSOM_EVENT_001" ascii

    condition:
        $marker
}
