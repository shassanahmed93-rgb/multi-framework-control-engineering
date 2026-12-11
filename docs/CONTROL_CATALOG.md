# Control Catalogue

Generated from `controls/controls.json`. Total controls: **25**.

| ID | Control | Owner | Test frequency | Status | Evidence source |
|---|---|---|---|---|---|
| AST-01 | Asset inventory | IT Operations | quarterly | defined | Cloud asset inventory export |
| AST-02 | Data classification | Data Owners | quarterly | defined | Data catalogue and repository labels |
| BCP-01 | Backup execution | IT Operations | quarterly | defined | Backup platform job reports |
| BCP-02 | Restore testing | IT Operations | quarterly | defined | Backup restoration test records |
| CHG-01 | Change approval | Engineering | quarterly | defined | Change management records |
| CHG-02 | Separation of duties in deployment | Engineering | quarterly | defined | Repository branch protection settings |
| CRY-01 | Encryption at rest | Cloud Engineering | quarterly | defined | Cloud storage configuration export |
| CRY-02 | Encryption in transit | Platform Engineering | quarterly | defined | TLS configuration scan report |
| GOV-01 | Security policy review | Security Governance | quarterly | defined | Policy register and approval history |
| IAM-01 | Unique user identities | IAM | quarterly | defined | Identity provider user export |
| IAM-02 | Multi-factor authentication | IAM | quarterly | defined | Identity provider MFA policy export |
| IAM-03 | Privileged access restriction | Security Engineering | quarterly | defined | Privileged group membership export |
| IAM-04 | Access reviews | System Owners | quarterly | defined | Quarterly access review records |
| IAM-05 | Joiner-mover-leaver process | People Operations | quarterly | defined | HRIS events and access tickets |
| IR-01 | Incident response plan | Security Operations | quarterly | defined | Approved incident response plan |
| IR-02 | Incident exercises | Security Operations | quarterly | defined | Tabletop exercise reports |
| LOG-01 | Security event logging | Security Operations | quarterly | defined | Central logging source inventory |
| LOG-02 | Log protection and retention | Security Operations | quarterly | defined | Logging platform retention and IAM settings |
| PRV-01 | Data retention and deletion | Privacy | quarterly | defined | Retention schedules and deletion logs |
| SDLC-01 | Secure code review | Engineering | quarterly | defined | Pull request review and CI records |
| SDLC-02 | Secrets management | Platform Engineering | quarterly | defined | Secret scanning alerts and vault configuration |
| TPR-01 | Supplier security due diligence | Procurement | quarterly | defined | Supplier assessment records |
| TPR-02 | Supplier reassessment | Procurement | quarterly | defined | Supplier reassessment register |
| VUL-01 | Vulnerability scanning | Security Engineering | quarterly | defined | Vulnerability scanner reports |
| VUL-02 | Remediation tracking | System Owners | quarterly | defined | Vulnerability remediation tickets |

## Test procedures

### AST-01 · Asset inventory

Reconcile cloud and endpoint inventory against approved asset records; investigate unknown assets.

**Framework mappings:** ISO/IEC 27001:2022: A.5.9; SOC 2: CC6.1; NIST CSF 2.0: ID.AM-01

### AST-02 · Data classification

Sample repositories and datasets and verify classification labels match the data classification policy.

**Framework mappings:** ISO/IEC 27001:2022: A.5.12; SOC 2: C1.1; NIST CSF 2.0: ID.AM-07

### BCP-01 · Backup execution

Inspect backup job results and verify critical systems have successful backups within defined objectives.

**Framework mappings:** ISO/IEC 27001:2022: A.8.13; SOC 2: A1.2; NIST CSF 2.0: PR.DS-11

### BCP-02 · Restore testing

Review restore test evidence and confirm results, recovery duration, and follow-up actions are documented.

**Framework mappings:** ISO/IEC 27001:2022: A.8.13; SOC 2: A1.3; NIST CSF 2.0: RC.RP-03

### CHG-01 · Change approval

Sample production changes and verify documented review, approval, testing, and deployment traceability.

**Framework mappings:** ISO/IEC 27001:2022: A.8.32; SOC 2: CC8.1; NIST CSF 2.0: PR.PS-04

### CHG-02 · Separation of duties in deployment

Verify production deployment permissions and branch protections prevent unreviewed self-approval where required.

**Framework mappings:** ISO/IEC 27001:2022: A.8.32; SOC 2: CC8.1; NIST CSF 2.0: PR.PS-04

### CRY-01 · Encryption at rest

Inspect storage configurations and confirm encryption is enabled using approved key management.

**Framework mappings:** ISO/IEC 27001:2022: A.8.24; SOC 2: CC6.7; NIST CSF 2.0: PR.DS-01

### CRY-02 · Encryption in transit

Inspect externally reachable service configurations and confirm modern TLS is enforced.

**Framework mappings:** ISO/IEC 27001:2022: A.8.24; SOC 2: CC6.7; NIST CSF 2.0: PR.DS-02

### GOV-01 · Security policy review

Confirm core security policies have an accountable owner, approval, review date, and communicated version.

**Framework mappings:** ISO/IEC 27001:2022: A.5.1; SOC 2: CC5.3; NIST CSF 2.0: GV.PO-01

### IAM-01 · Unique user identities

Verify each workforce member has a unique identity; sample active accounts and compare to the approved personnel roster.

**Framework mappings:** ISO/IEC 27001:2022: A.5.16; SOC 2: CC6.1; NIST CSF 2.0: PR.AA-01

### IAM-02 · Multi-factor authentication

Inspect MFA enforcement for workforce and privileged accounts; fail if any in-scope account is exempt without approval.

**Framework mappings:** ISO/IEC 27001:2022: A.8.5; SOC 2: CC6.1; NIST CSF 2.0: PR.AA-03

### IAM-03 · Privileged access restriction

Compare privileged group membership to approved access requests and confirm least privilege.

**Framework mappings:** ISO/IEC 27001:2022: A.8.2; SOC 2: CC6.3; NIST CSF 2.0: PR.AA-05

### IAM-04 · Access reviews

Confirm quarterly access reviews are completed, exceptions are tracked, and removals are evidenced.

**Framework mappings:** ISO/IEC 27001:2022: A.5.18; SOC 2: CC6.2; NIST CSF 2.0: PR.AA-05

### IAM-05 · Joiner-mover-leaver process

Sample hires, role changes, and departures and verify access is provisioned, adjusted, or revoked promptly.

**Framework mappings:** ISO/IEC 27001:2022: A.5.16; SOC 2: CC6.2; NIST CSF 2.0: PR.AA-01

### IR-01 · Incident response plan

Verify the incident response plan defines roles, escalation, communications, and decision authority.

**Framework mappings:** ISO/IEC 27001:2022: A.5.24; SOC 2: CC7.4; NIST CSF 2.0: RS.MA-01

### IR-02 · Incident exercises

Confirm incident response exercises occur periodically and lessons learned have assigned actions.

**Framework mappings:** ISO/IEC 27001:2022: A.5.24; SOC 2: CC7.4; NIST CSF 2.0: RS.MA-02

### LOG-01 · Security event logging

Verify critical systems generate authentication, administrative, and security-relevant events.

**Framework mappings:** ISO/IEC 27001:2022: A.8.15; SOC 2: CC7.2; NIST CSF 2.0: DE.CM-01

### LOG-02 · Log protection and retention

Inspect access controls, retention settings, and deletion protections for centralized logs.

**Framework mappings:** ISO/IEC 27001:2022: A.8.15; SOC 2: CC7.2; NIST CSF 2.0: PR.DS-11

### PRV-01 · Data retention and deletion

Verify retention schedules are approved and sample deletion requests or lifecycle jobs for evidence of execution.

**Framework mappings:** ISO/IEC 27001:2022: A.5.34; SOC 2: P4.2; NIST CSF 2.0: PR.DS-01

### SDLC-01 · Secure code review

Sample merged code changes and verify peer review and automated security checks are completed.

**Framework mappings:** ISO/IEC 27001:2022: A.8.28; SOC 2: CC8.1; NIST CSF 2.0: PR.PS-06

### SDLC-02 · Secrets management

Scan approved repositories for exposed secrets and inspect use of managed secret storage.

**Framework mappings:** ISO/IEC 27001:2022: A.8.12; SOC 2: CC6.1; NIST CSF 2.0: PR.DS-01

### TPR-01 · Supplier security due diligence

Sample new critical suppliers and verify security risk assessment occurs before onboarding.

**Framework mappings:** ISO/IEC 27001:2022: A.5.19; SOC 2: CC9.2; NIST CSF 2.0: GV.SC-06

### TPR-02 · Supplier reassessment

Verify critical suppliers are reassessed at a defined cadence and material changes trigger review.

**Framework mappings:** ISO/IEC 27001:2022: A.5.22; SOC 2: CC9.2; NIST CSF 2.0: GV.SC-07

### VUL-01 · Vulnerability scanning

Confirm in-scope assets are scanned on schedule and findings are triaged by severity.

**Framework mappings:** ISO/IEC 27001:2022: A.8.8; SOC 2: CC7.1; NIST CSF 2.0: ID.RA-01

### VUL-02 · Remediation tracking

Sample vulnerabilities and verify owners, due dates, risk acceptance, and closure evidence are recorded.

**Framework mappings:** ISO/IEC 27001:2022: A.8.8; SOC 2: CC7.1; NIST CSF 2.0: ID.RA-06

