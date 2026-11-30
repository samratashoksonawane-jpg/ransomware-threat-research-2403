
# References — Reinforcement-Learning Ransomware

**Researcher:** Samrat Ashok Sonawane  
**Student ID:** 2403  
**Research Topic:** Reinforcement-Learning Ransomware

These references support the reinforcement-learning fundamentals, conventional ransomware analysis, MITRE ATT&CK mappings, and defensive detection techniques used in this research.

## 1. Reinforcement Learning

### Reference 1
**Title:** Reinforcement Learning: An Introduction (Second Edition)

**Authors:** Richard S. Sutton and Andrew G. Barto

**Publisher:** MIT Press, 2018

**Relevance:** Provides foundational concepts covering agents, environments, reward functions, policies, value functions, exploration, and Q-learning.

Link: http://incompleteideas.net/book/RLbook2020.pdf

### Reference 2
**Title:** Q-learning

**Authors:** Christopher J. C. H. Watkins and Peter Dayan

**Publication:** Machine Learning, Volume 8, pages 279–292, 1992.

**Relevance:** Foundational research describing the Q-learning algorithm used in the defensive simulation.

DOI: https://doi.org/10.1007/BF00992698

## 2. MITRE ATT&CK Framework

**Organization:** MITRE

**Framework:** MITRE ATT&CK Enterprise

**Relevance:** Supports the analysis and classification of conventional adversary tactics and techniques.

Relevant technique references:

| Technique | Official Reference |
|---|---|
| T1566 – Phishing | https://attack.mitre.org/techniques/T1566/ |
| T1190 – Exploit Public-Facing Application | https://attack.mitre.org/techniques/T1190/ |
| T1078 – Valid Accounts | https://attack.mitre.org/techniques/T1078/ |
| T1082 – System Information Discovery | https://attack.mitre.org/techniques/T1082/ |
| T1083 – File and Directory Discovery | https://attack.mitre.org/techniques/T1083/ |
| T1018 – Remote System Discovery | https://attack.mitre.org/techniques/T1018/ |
| T1021 – Remote Services | https://attack.mitre.org/techniques/T1021/ |
| T1486 – Data Encrypted for Impact | https://attack.mitre.org/techniques/T1486/ |
| T1490 – Inhibit System Recovery | https://attack.mitre.org/techniques/T1490/ |

## 3. YARA Detection Engineering

**Organization:** YARA Project

**Documentation:** YARA Documentation

**Relevance:** Supports the creation and understanding of pattern-matching rules for identifying file contents and other artifacts.

Official documentation:

https://yara.readthedocs.io/en/stable/

## 4. Sigma Detection Engineering

**Organization:** SigmaHQ

**Project:** Sigma Generic Signature Format

**Relevance:** Provides the detection-rule format and specification used for the synthetic Windows event detection demonstration.

Official repositories:

Sigma specification:
https://github.com/SigmaHQ/sigma-specification

Sigma CLI:
https://github.com/SigmaHQ/sigma-cli

## 5. Windows System Monitoring

**Organization:** Microsoft

**Documentation:** Sysinternals System Monitor (Sysmon)

**Relevance:** Provides technical documentation for Windows system monitoring, including process creation and file creation events.

Official documentation:

https://learn.microsoft.com/en-us/sysinternals/downloads/sysmon

## 6. Ransomware Defense and Incident Response

### Reference 1

**Organization:** National Institute of Standards and Technology (NIST)

**Publication:** Computer Security Incident Handling Guide, SP 800-61 Revision 2.

**Relevance:** Provides guidance on incident handling, preparation, detection, analysis, containment, eradication, and recovery.

Official publication:

https://csrc.nist.gov/pubs/sp/800/61/r2/final

### Reference 2

**Organization:** Cybersecurity and Infrastructure Security Agency (CISA)

**Publication:** StopRansomware Guide.

**Relevance:** Provides defensive guidance for ransomware prevention, detection, incident response, and recovery.

Official resource:

https://www.cisa.gov/stopransomware/ransomware-guide

## 7. Research Scope and Evidence Limitations

The references above support established reinforcement-learning algorithms, conventional ransomware behaviors, attack classification, and defensive security practices.

They do not establish that a particular real-world ransomware family uses reinforcement learning.

The reinforcement-learning ransomware architecture discussed in this project is a hypothetical academic threat model.

The Python demonstration is an original defensive experiment using synthetic security alerts.

No real malware sample was reverse-engineered or executed as part of this demonstration.

## 8. Citation Practice

Research claims should be attributed to the appropriate references.

The following citation mapping is recommended:

- Reinforcement-learning fundamentals: References 1 and 2 in Section 1.
- Attack lifecycle and technique classification: MITRE ATT&CK references.
- YARA detection: YARA documentation.
- Sigma detection: Sigma specification and CLI documentation.
- Windows event monitoring: Microsoft Sysmon documentation.
- Defensive recommendations: NIST and CISA publications.

**Research integrity statement:** Hypothetical capabilities, simulation results, and documented real-world behavior must remain clearly distinguished throughout the project.
