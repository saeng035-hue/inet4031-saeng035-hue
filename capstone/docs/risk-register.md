
# Capstone Risk Register
## Harborlight Logistics – Applied Data Science

## 1. Purpose

This risk register identifies potential security,
operational, data quality, and project risks.

The goal is to understand each risk, identify actions
that can reduce it, and document the remaining risk
before final project submission.

## 2. Risk Assessment Method

Each risk is evaluated using likelihood and impact
on a scale from 1 to 5.

| Score | Likelihood | Impact |
|---|---|---|
| 1 | Rare | Minimal |
| 2 | Unlikely | Minor |
| 3 | Possible | Moderate |
| 4 | Likely | Major |
| 5 | Almost certain | Severe |

Risk Score = Likelihood x Impact

| Risk Score | Risk Level |
|---|---|
| 1-4 | Low |
| 5-9 | Medium |
| 10-16 | High |
| 17-25 | Critical |

The scores are qualitative project assessments.
After-mitigation scores are estimated targets,
not verified outcomes.

## 3. Risk Register

| ID | Risk | Before L | Before I | Before Score | Mitigation | After L | After I | After Score |
|---|---|---:|---:|---:|---|---:|---:|---:|
| R01 | Unauthorized SSH access | 4 | 4 | 16 | Use SSH keys and disable password authentication | 2 | 4 | 8 |
| R02 | Unrestricted host network access | 4 | 4 | 16 | Configure and test host firewall rules | 2 | 4 | 8 |
| R03 | Exposure of OpenTofu state secrets | 4 | 5 | 20 | Restrict permissions and use protected encrypted storage | 2 | 5 | 10 |
| R04 | Database container running as root | 3 | 5 | 15 | Test non-root database configuration | 2 | 5 | 10 |
| R05 | Unauthorized filesystem modification | 3 | 4 | 12 | Use read-only container filesystem where supported | 2 | 4 | 8 |
| R06 | Incomplete security scanning | 3 | 4 | 12 | Expand automated security checks | 2 | 4 | 8 |
| R07 | GitHub ruleset removal | 3 | 4 | 12 | Restrict administrator access and review rulesets | 2 | 4 | 8 |
| R08 | Database and backup loss during VM failure | 4 | 5 | 20 | Maintain verified off-VM backups | 2 | 3 | 6 |
| R09 | Missed backups when VM is offline | 3 | 4 | 12 | Monitor backup freshness and missed jobs | 2 | 4 | 8 |
| R10 | Application or database outage | 3 | 4 | 12 | Use health monitoring and tested recovery procedures | 2 | 3 | 6 |
| R11 | Incomplete or invalid ticket data | 3 | 4 | 12 | Run automated data quality checks | 1 | 4 | 4 |
| R12 | Misleading synthetic data conclusions | 4 | 4 | 16 | Document simulated patterns and limitations | 2 | 4 | 8 |
| R13 | Incorrect staffing assumptions | 4 | 4 | 16 | Document assumptions and test growth scenarios | 3 | 4 | 12 |
| R14 | Missing Python dependencies | 3 | 3 | 9 | Maintain requirements.txt and test installation | 1 | 3 | 3 |
| R15 | Fresh VM rebuild failure | 4 | 4 | 16 | Create a runbook and perform a clean rebuild | 2 | 4 | 8 |
| R16 | Accidental Git changes | 3 | 4 | 12 | Review staged files and use pull requests | 1 | 4 | 4 |

## 4. Mitigation Status

| Risk ID | Current Status | Evidence or Next Action |
|---|---|---|
| R01 | OPEN | Password-based SSH remains a known limitation |
| R02 | OPEN | Host firewall is not configured |
| R03 | PARTIAL | Private file permissions are documented; encryption is pending |
| R04 | OPEN | Database container runs as root |
| R05 | OPEN | Web container filesystem remains writable |
| R06 | PARTIAL | Week 8 security scan covers six rules |
| R07 | PARTIAL | GitHub ruleset is documented but requires verification |
| R08 | OPEN | Backups remain on the same VM |
| R09 | PARTIAL | Five-minute backup schedule documented |
| R10 | PARTIAL | Previous monitoring and recovery tests passed |
| R11 | IMPLEMENTED | All six data quality checks passed |
| R12 | IMPLEMENTED | Synthetic data limitations documented |
| R13 | PARTIAL | Assumptions and growth scenario documented |
| R14 | PARTIAL | Dependencies work on current VM; fresh installation pending |
| R15 | PENDING | Fresh VM rebuild not yet completed |
| R16 | IMPLEMENTED | Staged files reviewed and pull request created |

## 5. Priority Risks

### Exposure of OpenTofu State Secrets

OpenTofu state may contain sensitive information in
plain text. File permissions provide some protection,
but additional secure storage is recommended.

### Database and Backup Loss

The database and backups are stored on the same VM.
A complete VM failure could result in the loss of both.
Off-VM backups are recommended.

### Incorrect Staffing Assumptions

The staffing calculation assumes 30 minutes of active
handling time and 75 percent agent utilization.

These assumptions have not been validated using real
business records. Actual handling times and staffing
schedules are required before making hiring decisions.

### Fresh VM Rebuild Failure

The current environment is working, but the project
must also be reproducible on a fresh VM.

A complete rebuild will be performed and any problems
will be recorded in REBUILD-GAPS.md.

## 6. Risk Ownership and Review

As the individual capstone student, I am responsible
for documenting risks, completing required tests,
and reporting unresolved limitations.

Risks will be reviewed again during Week 13 after
the final environment checks and fresh VM rebuild.

Recommended infrastructure changes will not be marked
as completed unless they have been implemented and tested.

## 7. Conclusion

This register identifies 16 risks affecting the
security, reliability, reproducibility, and accuracy
of the Applied Data Science project.

Data quality validation and version control procedures
have been implemented successfully.

Several infrastructure risks remain open or partially
mitigated. These limitations are documented honestly
and will be reviewed during final capstone testing.
