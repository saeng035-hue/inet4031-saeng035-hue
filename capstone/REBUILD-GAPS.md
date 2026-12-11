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