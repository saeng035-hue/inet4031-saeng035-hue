
# Capstone Control Matrix
## Harborlight Logistics – Applied Data Science

## 1. Purpose

This control matrix identifies the security, operational,
data quality, and recovery controls used in the capstone.

The purpose is to reduce project risks, protect the
environment, maintain reliable data, and support
reproducible analysis.

The matrix builds on the security hardening completed
in Week 8, database observability and backup testing
completed in Week 9, and data science testing completed
during Weeks 11 and 12.

## 2. Control Status Definitions

- PASS: Verified through a completed capstone test.
- PREVIOUSLY VERIFIED: Verified during an earlier lab.
- DOCUMENTED: Described in earlier project documentation
  but requires current verification.
- PARTIAL: A control exists but has known limitations.
- PENDING: Additional testing is required.

## 3. Security Controls

| ID | Control | Purpose | Verification or Evidence | Status |
|---|---|---|---|---|
| C01 | Non-root web container | Reduce container privilege | Web runs as user 10001, Week 8 README | DOCUMENTED |
| C02 | Privilege escalation prevention | Prevent unauthorized privilege increases | Web security context, Week 8 README | DOCUMENTED |
| C03 | Linux capability restrictions | Reduce unnecessary container permissions | Web capabilities removed, Week 8 README | DOCUMENTED |
| C04 | CPU and memory limits | Prevent excessive resource consumption | Deployment resource limits, Week 8 README | DOCUMENTED |
| C05 | Network segmentation | Restrict database access to web pods | NetworkPolicy, Week 8 README | DOCUMENTED |
| C06 | Pull request security scanning | Detect insecure infrastructure changes | Security gate and ruleset, Week 8 README | DOCUMENTED |
| C07 | Deployment approval | Prevent unintended destructive changes | Saved OpenTofu plan and manual approval | DOCUMENTED |
| C08 | Sensitive file permissions | Restrict access to state and log files | Private file permissions, Week 8 README | PARTIAL |

## 4. Operational and Recovery Controls

| ID | Control | Purpose | Verification or Evidence | Status |
|---|---|---|---|---|
| C09 | Kubernetes availability | Maintain a functioning cluster | Week 11 QA report, node Ready | PREVIOUSLY VERIFIED |
| C10 | Application health monitoring | Detect application failures | Week 11 application health check OK | PREVIOUSLY VERIFIED |
| C11 | Database monitoring | Detect database connectivity problems | Week 9 pg_up = 1 | PREVIOUSLY VERIFIED |
| C12 | Automated database backups | Reduce potential data loss | Five-minute cron schedule, Week 9 README | PREVIOUSLY VERIFIED |
| C13 | Backup retention | Limit unnecessary storage consumption | Newest 12 backups retained, Week 9 README | DOCUMENTED |
| C14 | Database recovery testing | Verify that backups can restore data | November 4 recovery drill, 24 seconds | PREVIOUSLY VERIFIED |

## 5. Data Science Controls

| ID | Control | Purpose | Verification or Evidence | Status |
|---|---|---|---|---|
| C15 | Synthetic data privacy | Avoid exposing real customer information | generate_data.py and DATA.md | PASS |
| C16 | Dataset size validation | Ensure sufficient records for analysis | 10,003 records, data_quality.csv | PASS |
| C17 | Date coverage validation | Ensure sufficient historical coverage | 136 days, data_quality.csv | PASS |
| C18 | Category completeness | Prevent incomplete category analysis | Zero missing categories | PASS |
| C19 | Resolution completeness | Ensure closed tickets have durations | Zero missing closed ticket durations | PASS |
| C20 | Record integrity | Prevent duplicate IDs and negative durations | Zero duplicate IDs and negative durations | PASS |
| C21 | Reproducible analysis | Ensure consistent analytical results | Fixed seed 4031 and successful pipeline | PASS |
| C22 | Version control | Maintain traceability of project changes | Git commits and pull request #18 | PASS |

## 6. Known Control Limitations

The existing environment has several limitations that
require additional attention.

- SSH still allows password authentication.
- The VM does not have a host firewall.
- OpenTofu state contains secrets in plain text.
- The database container runs as root.
- The web container can write to its filesystem.
- The security scan covers only six rules in week-5.
- Repository administrators can remove the GitHub ruleset.
- Database backups are stored on the same VM.
- Backup scheduling depends on the VM remaining active.
- Synthetic data does not represent actual company activity.

These limitations will be addressed in the risk register.
They are not considered fully resolved.

## 7. Final Verification Plan

Before final submission, the following activities will
be completed:

- Recheck Kubernetes and application health.
- Verify current workload security settings.
- Verify the current NetworkPolicy.
- Check database monitoring and backup health.
- Inspect all three generated charts.
- Run the repeatable evidence collection script.
- Rebuild the environment on a fresh VM.
- Record any rebuild problems and remaining limitations.

## 8. Conclusion

The control matrix contains 22 controls covering security,
operational availability, database recovery, data quality,
privacy, reproducibility, and version control.

The Applied Data Science quality checks and analysis
pipeline passed during Week 12.

Previously implemented infrastructure controls require
final verification before the capstone is submitted.
