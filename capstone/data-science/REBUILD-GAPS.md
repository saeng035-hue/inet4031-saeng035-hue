# Fresh VM Rebuild – Gaps and Results

## 1. Rebuild Overview

The rebuild was performed on a new VirtualBox virtual machine named INET4031-Rebuild using Ubuntu 26.04.1 LTS. The project was cloned directly from GitHub using the week11-kickoff branch instead of copying files from the original VM.

## 2. Rebuild Results

| Component | Result |
|---|---|
| Ubuntu installation | Passed |
| Git and Python installation | Passed |
| GitHub repository clone | Passed |
| Python dependency installation | Passed |
| Data science output generation | Passed |
| Staffing results comparison | Passed |
| Docker application image build | Passed |
| k3s installation | Passed |
| Kubernetes node readiness | Passed |
| OpenTofu initialization and validation | Passed |
| Database persistent storage | Passed |
| Database exporter startup | Passed |
| PostgreSQL readiness | Failed |
| Web application deployment | Incomplete |
| Prometheus installation | Pending |
| Full infrastructure rebuild | Partial |

## 3. Identified Rebuild Gaps

| Issue | Resolution | Status |
|---|---|---|
| Ubuntu installation froze during security updates | Recovered installation and verified Ubuntu login | Resolved |
| Week 7 README missing | Used available repository documentation and deployment scripts | Documentation gap |
| Week 10 directory missing | Identified during repository inspection | Open |
| Kubernetes configuration permission denied | Configured a user-owned kubeconfig and exported KUBECONFIG | Resolved |
| OpenTofu installation failed because of the CD-ROM package source | Disabled the unavailable CD-ROM source and retried installation | Resolved |
| PostgreSQL failed its readiness probe | Reviewed events, storage, container processes, and retried database pod startup | Unresolved |

## 4. Data Science Reproducibility

The data science pipeline generated all ten expected output files on the fresh VM. The staffing results matched the original analysis:

- Peak weekday hour: 10:00 UTC
- Average peak-hour arrivals: 8.45
- Estimated concurrent agents needed: 6
- Estimated agents needed with 20% growth: 7

These results demonstrate that the staffing analysis can be reproduced independently of the original VM and PostgreSQL deployment.

## 5. Remaining Infrastructure Issue

PostgreSQL remained at 0/1 Ready even though its container was running and persistent storage was successfully bound. OpenTofu timed out while waiting for the database deployment. Recreating the database pod did not resolve the issue.

The exact root cause has not been confirmed. The web application deployment and full infrastructure verification remain incomplete.

## 6. Recommended Improvements

- Add complete infrastructure installation instructions to the repository.
- Document tested versions of infrastructure tools and container images.
- Investigate PostgreSQL container startup behavior.
- Verify application health and monitoring after resolving the database issue.
- Repeat the full rebuild to confirm that the documented process works.

## 7. Conclusion

The data science portion of the project was successfully reproduced on a fresh VM. However, the complete infrastructure rebuild was only partially successful because PostgreSQL did not become ready. The original VM was preserved, and the rebuild limitations are documented for future troubleshooting.

## Additional Rebuild Troubleshooting — December 11, 2026

Further troubleshooting was performed on the fresh rebuild VM to resolve the PostgreSQL startup issue.

| Troubleshooting Action | Result |
|---|---|
| Reinstalled k3s to match the original VM version | Completed; database issue remained |
| Tested kernel 7.0.0-42-generic | Database issue remained |
| Tested PostgreSQL independently using Docker | Passed |
| Applied TA-recommended security context with UID and GID 999 | Resolved the original gosu startup blocker |
| Corrected persistent volume ownership to 999:999 | Resolved storage permission errors |
| Verified PostgreSQL initialization | Passed |
| Verified database creation | Passed |
| Verified PostgreSQL readiness | Failed |
| Investigated kernel security logs | Confirmed AppArmor signal denials |

### Remaining Issue

PostgreSQL successfully initializes and creates the database. However, AppArmor prevents PostgreSQL processes from sending required signals.

The observed errors include:

- pg_ctl: could not send stop signal: Permission denied
- FATAL: could not signal for checkpoint: Permission denied
- AppArmor DENIED operation="signal"

The affected security profile is `cri-containerd.apparmor.d`.

### Next Steps

- Request additional guidance from the TA.
- Identify an approved, targeted AppArmor correction.
- Document the required storage preparation process.
- Retest PostgreSQL readiness.
- Complete the web application deployment.
- Verify Prometheus monitoring and automated backups.
- Update the README and runbook with the verified solution.
- Complete another infrastructure rebuild verification.

### Updated Rebuild Status

The Applied Data Science pipeline successfully reproduced all tracked outputs on the fresh VM without differences.

The supporting infrastructure rebuild remains partially complete due to the PostgreSQL AppArmor restriction.

The original VM and existing project files have been preserved. AppArmor has not been disabled.

## Final Rebuild Resolution — December 11, 2026

With TA approval, the PostgreSQL security configuration was updated in Week 4 and Week 5. A targeted AppArmor exception was applied to the PostgreSQL container without disabling AppArmor across the entire VM.

### Final Verification Results

| Component | Result |
|---|---|
| Data science pipeline | PASS |
| Reproduced CSV and chart outputs | PASS |
| OpenTofu deployment | PASS |
| PostgreSQL readiness | PASS |
| PostgreSQL AppArmor exception | PASS |
| Web application health | PASS |
| Prometheus installation | PASS |
| Database exporter | PASS |
| Manual database backup | PASS |
| Automatic backup schedule | PASS - scheduled backup verified at 21:20 UTC |

### Additional Gaps Identified

- PostgreSQL persistent volume ownership required correction to UID and GID 999.
- Helm installation instructions were missing.
- The backup directory and cron schedule required configuration on the fresh VM.

### Final Conclusion

The data science pipeline and supporting infrastructure were successfully reproduced on the fresh Ubuntu VM after troubleshooting and applying TA-approved corrections.

The original VM was preserved throughout the process. The PostgreSQL AppArmor exception reduces container security confinement and should be reviewed before production use.

A repeat rebuild using the updated documentation is still recommended to confirm that all corrections are reproducible.