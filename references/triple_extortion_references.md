
# References — AI-Assisted Triple-Extortion Ransomware

**Researcher:** Samrat Ashok Sonawane  
**Student ID:** 2403  
**Research Topic:** AI-Assisted Triple-Extortion Ransomware

## 1. Ransomware and Extortion Research

### Reference 1

**Organization:** Cybersecurity and Infrastructure Security Agency (CISA)

**Publication:** #StopRansomware Guide

**Relevance:**
Provides guidance on ransomware behavior, prevention, detection, incident response, and recovery.

Official resource:
https://www.cisa.gov/stopransomware/ransomware-guide

### Reference 2

**Organization:** European Union Agency for Cybersecurity (ENISA)

**Resource:** ENISA Threat Landscape

**Relevance:**
Provides research into cybersecurity threats, ransomware trends, and evolving threat-actor activities.

Official resource:
https://www.enisa.europa.eu/topics/cyber-threats/threat-landscape

## 2. MITRE ATT&CK Framework

**Organization:** MITRE

**Framework:** MITRE ATT&CK Enterprise

**Relevance:**
Supports the classification of conventional adversary behaviors associated with ransomware, data collection, exfiltration, and denial-of-service activity.

Relevant techniques:

| Technique | Official Reference |
|---|---|
| T1566 – Phishing | https://attack.mitre.org/techniques/T1566/ |
| T1190 – Exploit Public-Facing Application | https://attack.mitre.org/techniques/T1190/ |
| T1078 – Valid Accounts | https://attack.mitre.org/techniques/T1078/ |
| T1082 – System Information Discovery | https://attack.mitre.org/techniques/T1082/ |
| T1083 – File and Directory Discovery | https://attack.mitre.org/techniques/T1083/ |
| T1005 – Data from Local System | https://attack.mitre.org/techniques/T1005/ |
| T1039 – Data from Network Shared Drive | https://attack.mitre.org/techniques/T1039/ |
| T1041 – Exfiltration Over C2 Channel | https://attack.mitre.org/techniques/T1041/ |
| T1567 – Exfiltration Over Web Service | https://attack.mitre.org/techniques/T1567/ |
| T1486 – Data Encrypted for Impact | https://attack.mitre.org/techniques/T1486/ |
| T1490 – Inhibit System Recovery | https://attack.mitre.org/techniques/T1490/ |
| T1489 – Service Stop | https://attack.mitre.org/techniques/T1489/ |
| T1498 – Network Denial of Service | https://attack.mitre.org/techniques/T1498/ |
| T1499 – Endpoint Denial of Service | https://attack.mitre.org/techniques/T1499/ |

These mappings describe conventional adversary techniques. They do not establish AI involvement or prove that all techniques occur in every triple-extortion incident.

## 3. Distributed Denial-of-Service Research

**Organization:** MITRE

**Resource:** MITRE ATT&CK Enterprise – Impact Techniques

**Relevant techniques:**

- T1498 – Network Denial of Service.
- T1499 – Endpoint Denial of Service.

**Relevance:**
Supports the technical classification of network and endpoint availability disruption as potential additional pressure mechanisms.

Official resources:

https://attack.mitre.org/techniques/T1498/

https://attack.mitre.org/techniques/T1499/

## 4. YARA Detection Engineering

**Organization:** YARA Project

**Documentation:** YARA Documentation

**Relevance:**
Supports the development of pattern-matching detection rules and the identification of synthetic research markers.

Official documentation:

https://yara.readthedocs.io/en/stable/

## 5. Sigma Detection Engineering

**Organization:** SigmaHQ

**Project:** Sigma Generic Signature Format

**Relevance:**
Provides the detection-rule specification and command-line tooling used to create and validate the synthetic Windows event detection rule.

Official resources:

Sigma specification:
https://github.com/SigmaHQ/sigma-specification

Sigma CLI:
https://github.com/SigmaHQ/sigma-cli

## 6. Windows System Monitoring

**Organization:** Microsoft

**Documentation:** Sysinternals System Monitor (Sysmon)

**Relevance:**
Explains Windows system monitoring and event generation, including file-creation events used in the demonstration.

Official documentation:

https://learn.microsoft.com/en-us/sysinternals/downloads/sysmon

## 7. Incident Response and Cybersecurity Frameworks

### Reference 1

**Organization:** National Institute of Standards and Technology (NIST)

**Publication:** Computer Security Incident Handling Guide, SP 800-61 Revision 3.

**Relevance:**
Provides guidance on cybersecurity incident preparation, detection, response, and recovery.

Official publication:

https://csrc.nist.gov/pubs/sp/800/61/r3/final

### Reference 2

**Organization:** National Institute of Standards and Technology (NIST)

**Framework:** Cybersecurity Framework 2.0.

**Relevance:**
Provides a framework for managing cybersecurity risks through governance, identification, protection, detection, response, and recovery.

Official resource:

https://www.nist.gov/cyberframework

## 8. Artificial Intelligence Research

**Organization:** National Institute of Standards and Technology (NIST)

**Framework:** Artificial Intelligence Risk Management Framework (AI RMF 1.0).

**Relevance:**
Provides guidance for understanding and managing risks associated with AI systems.

It supports the discussion of AI concepts, evaluation, reliability, and responsible use.

Official resource:

https://www.nist.gov/itl/ai-risk-management-framework

This framework does not establish that ransomware operators use AI.

## 9. Research Scope and Evidence Limitations

The references in this document support established ransomware behavior, denial-of-service concepts, threat classification, detection engineering, and cybersecurity incident response.

The terminology surrounding triple extortion can vary between incidents and research publications. The three-part model used in this project is a working definition:

1. Encryption and operational disruption.
2. Data theft and disclosure threats.
3. An additional pressure mechanism.

The third mechanism may involve service disruption, stakeholder communication, or another form of coercion. It should be established using incident-specific evidence.

The references listed above do not independently establish that a particular real-world ransomware family uses artificial intelligence to coordinate triple-extortion activities.

The AI-assisted capabilities in this project remain conceptual research hypotheses.

The Python demonstration is an original defensive experiment using synthetic incident descriptions and predefined regular expressions. It does not implement a trained AI model.

No real ransomware sample was executed or reverse-engineered.

## 10. Citation Practice

Use these sources when discussing the corresponding subjects:

- Ransomware prevention and recovery: CISA.
- Ransomware threat trends: ENISA.
- Adversary techniques: MITRE ATT&CK.
- DDoS-related techniques: MITRE ATT&CK T1498 and T1499.
- YARA detection: YARA documentation.
- Sigma detection: Sigma specification.
- Windows event monitoring: Microsoft Sysmon documentation.
- Incident response: NIST SP 800-61 Revision 3.
- Cybersecurity risk management: NIST CSF 2.0.
- AI risk management: NIST AI RMF 1.0.

**Research integrity statement:** Established ransomware behavior, incident-specific evidence, hypothetical AI-assisted capabilities, and original simulation results must remain clearly distinguished throughout this project.
