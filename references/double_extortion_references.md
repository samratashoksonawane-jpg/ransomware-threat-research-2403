
# References — AI-Assisted Double-Extortion Ransomware

**Researcher:** Samrat Ashok Sonawane  
**Student ID:** 2403  
**Research Topic:** AI-Assisted Double-Extortion Ransomware

## 1. Ransomware and Double Extortion

### Reference 1

**Organization:** Cybersecurity and Infrastructure Security Agency (CISA)

**Publication:** #StopRansomware Guide

**Relevance:**
Provides guidance on ransomware threats, prevention, detection, incident response, and recovery. Supports the analysis of conventional ransomware behavior and defensive controls.

Official resource:
https://www.cisa.gov/stopransomware/ransomware-guide

### Reference 2

**Organization:** European Union Agency for Cybersecurity (ENISA)

**Publication:** ENISA Threat Landscape

**Relevance:**
Provides research into cybersecurity threats, including ransomware trends, threat actors, and evolving attack methods.

Official resource:
https://www.enisa.europa.eu/topics/cyber-threats/threat-landscape

## 2. MITRE ATT&CK Framework

**Organization:** MITRE

**Framework:** MITRE ATT&CK Enterprise

**Relevance:**
Supports classification of conventional adversary behaviors associated with ransomware incidents, including initial access, discovery, collection, exfiltration, and impact.

Relevant technique references:

| Technique | Official Reference |
|---|---|
| T1566 – Phishing | https://attack.mitre.org/techniques/T1566/ |
| T1190 – Exploit Public-Facing Application | https://attack.mitre.org/techniques/T1190/ |
| T1078 – Valid Accounts | https://attack.mitre.org/techniques/T1078/ |
| T1082 – System Information Discovery | https://attack.mitre.org/techniques/T1082/ |
| T1083 – File and Directory Discovery | https://attack.mitre.org/techniques/T1083/ |
| T1018 – Remote System Discovery | https://attack.mitre.org/techniques/T1018/ |
| T1005 – Data from Local System | https://attack.mitre.org/techniques/T1005/ |
| T1039 – Data from Network Shared Drive | https://attack.mitre.org/techniques/T1039/ |
| T1041 – Exfiltration Over C2 Channel | https://attack.mitre.org/techniques/T1041/ |
| T1567 – Exfiltration Over Web Service | https://attack.mitre.org/techniques/T1567/ |
| T1486 – Data Encrypted for Impact | https://attack.mitre.org/techniques/T1486/ |
| T1490 – Inhibit System Recovery | https://attack.mitre.org/techniques/T1490/ |

These techniques describe conventional adversary behavior. They do not establish AI usage.

## 3. YARA Detection Engineering

**Organization:** YARA Project

**Documentation:** YARA Documentation

**Relevance:**
Supports the development and understanding of pattern-matching rules used to identify file contents and other artifacts.

Official documentation:
https://yara.readthedocs.io/en/stable/

## 4. Sigma Detection Engineering

**Organization:** SigmaHQ

**Project:** Sigma Generic Signature Format

**Relevance:**
Provides the specification and tooling used to create and validate the synthetic Windows event detection rule in this project.

Official resources:

Sigma specification:
https://github.com/SigmaHQ/sigma-specification

Sigma CLI:
https://github.com/SigmaHQ/sigma-cli

## 5. Windows System Monitoring

**Organization:** Microsoft

**Documentation:** Sysinternals System Monitor (Sysmon)

**Relevance:**
Explains Windows system monitoring and event generation, including file-creation events used in the Sigma demonstration.

Official documentation:
https://learn.microsoft.com/en-us/sysinternals/downloads/sysmon

## 6. Incident Response and Recovery

### Reference 1

**Organization:** National Institute of Standards and Technology (NIST)

**Publication:** Computer Security Incident Handling Guide, SP 800-61 Revision 3.

**Relevance:**
Provides guidance for cybersecurity incident response, preparation, detection, response, and recovery.

Official publication:
https://csrc.nist.gov/pubs/sp/800/61/r3/final

### Reference 2

**Organization:** Cybersecurity and Infrastructure Security Agency (CISA)

**Publication:** #StopRansomware Guide

**Relevance:**
Provides practical recommendations for ransomware prevention, incident response, and recovery.

Official resource:
https://www.cisa.gov/stopransomware/ransomware-guide

## 7. Research Scope and Evidence Limitations

The references in this document support established ransomware behavior, double-extortion defense, conventional attack techniques, detection engineering, and incident response.

They do not establish that a particular real-world ransomware family uses artificial intelligence to perform double extortion.

The AI-assisted capabilities discussed in this project are conceptual research hypotheses unless supported by independent technical evidence.

The Python demonstration is an original defensive experiment using synthetic incident descriptions and predefined text patterns.

It uses regular-expression matching rather than a trained AI model.

No real malware sample was executed or reverse-engineered.

## 8. Citation Practice

Use the following references when discussing the corresponding subjects:

- Ransomware prevention and recovery: CISA.
- Ransomware threat trends: ENISA.
- Attack techniques: MITRE ATT&CK.
- YARA rule development: YARA documentation.
- Sigma rule development: Sigma specification.
- Windows event monitoring: Microsoft Sysmon documentation.
- Incident response: NIST SP 800-61 Revision 3.

**Research integrity statement:** Established double-extortion behavior, hypothetical AI-assisted capabilities, and original simulation results must remain clearly distinguished throughout this project.
