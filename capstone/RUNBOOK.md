
# Harborlight Logistics
## Applied Data Science Runbook

## 1. Purpose

This runbook explains how to install, operate, verify,
and troubleshoot the Applied Data Science capstone.

The project analyzes synthetic support tickets to
identify incident patterns, resolution times, and
staffing requirements.

## 2. System Requirements

- Ubuntu Linux virtual machine
- Git
- Python 3
- Python virtual environment
- Kubernetes (k3s) for infrastructure verification
- OpenTofu for infrastructure management
- PostgreSQL
- Prometheus
- Internet access for dependency installation

The data analysis pipeline can run independently
of the Kubernetes cluster because it uses synthetic
CSV data.

## 3. Repository Setup

Clone the project repository:

    git clone https://github.com/saeng035-hue/inet4031-saeng035-hue.git

Enter the repository:

    cd inet4031-saeng035-hue

During capstone development, use the project branch:

    git checkout week11-kickoff

After the pull request is approved and merged,
use the approved master branch instead.

## 4. Install Python Dependencies

Install Python and virtual environment support:

    sudo apt update
    sudo apt install -y python3 python3-venv python3-pip

Create the virtual environment:

    python3 -m venv ~/data-science-venv

Activate the environment:

    source ~/data-science-venv/bin/activate

Install the required packages from the repository root:

    pip install -r capstone/data-science/requirements.txt

Verify the required libraries:

    python -c "import pandas, matplotlib, scipy; print('Dependencies OK')"

## 5. Run the Data Science Pipeline

From the repository root, run:

    bash capstone/data-science/run_pipeline.sh

The pipeline generates the synthetic dataset,
validates data quality, creates summary tables,
generates charts, performs statistical analysis,
and calculates staffing requirements.

Expected completion message:

    PIPELINE COMPLETED SUCCESSFULLY

## 6. Generated Outputs

All generated files are stored in:

    capstone/data-science/output/

| File | Purpose |
|---|---|
| tickets.csv | Synthetic support ticket dataset |
| data_quality.csv | Data validation results |
| weekly_volume.csv | Weekly incident volume |
| resolution_by_category.csv | Median and P90 resolution times |
| category_counts.csv | Ranked incident categories |
| volume_trend.png | Weekly ticket volume chart |
| resolution_distribution.png | Resolution time chart |
| busiest_categories.png | Incident category chart |
| statistical_check.txt | Statistical trend results |
| staffing_estimate.txt | Staffing calculations |

## 7. Verify Analysis Results

From the repository root:

    cat capstone/data-science/output/data_quality.csv

Expected results:

- Total tickets: 10,003
- Date coverage: 136 days
- Missing categories: 0
- Missing closed ticket resolution times: 0
- Duplicate IDs: 0
- Negative resolution hours: 0
- All six quality checks: PASS

Review the staffing estimate:

    cat capstone/data-science/output/staffing_estimate.txt

Expected staffing results:

- Current peak-hour demand: 6 concurrent agents
- Demand with 20% growth: 7 concurrent agents

These results apply to the synthetic dataset and
the documented staffing assumptions.

## 8. Infrastructure Health Checks

The existing Kubernetes environment is managed
through the previous course labs.

Check Kubernetes nodes:

    kubectl get nodes

Check deployments and pods:

    kubectl get deployments -A
    kubectl get pods -A

Check application health:

    curl -fsS "http://$(kubectl get service web -o jsonpath='{.spec.clusterIP}'):8080/health"

Check database and backup health:

    bash week-9/check.sh

Check network policies:

    kubectl get networkpolicy -A

Use the Week 7, Week 8, and Week 9 documentation
when rebuilding the infrastructure.

Infrastructure changes must follow the existing
OpenTofu deployment and approval procedures.

## 9. Evidence Collection

From the repository root, run:

    bash capstone/scripts/collect_evidence.sh

The script collects infrastructure health,
security settings, database and backup checks,
data quality results, statistical results,
and documentation counts.

The generated report is stored at:

    capstone/evidence/evidence-report.txt

Review the final failed command count.

A successful command does not automatically prove
that the underlying control is effective.

Review evidence for sensitive information before
sharing or uploading it.

## 10. Backup and Recovery

Database backups are scheduled every five minutes
using the Week 9 backup configuration.

The current backup directory is:

    ~/backups/

View available backups:

    ls -lh ~/backups/

Use the Week 9 recovery procedure when database
recovery is necessary.

Select a verified backup created before the incident.

Database restoration is a potentially destructive
operation and must not be performed during routine
health checks.

Backups are currently stored on the same VM.
Off-VM backup storage is recommended.

## 11. Troubleshooting

| Problem | Recommended Action |
|---|---|
| Python virtual environment missing | Create the environment in Section 4 |
| Python package missing | Install requirements.txt again |
| Pipeline permission denied | Run the script using bash |
| Missing output files | Rerun the pipeline and review errors |
| Data quality check fails | Review the generator and analysis scripts |
| Kubernetes unavailable | Check k3s and node status |
| Application health check fails | Review web deployment and pod status |
| Database monitoring fails | Run the Week 9 health check |
| Backup missing or outdated | Review cron and backup configuration |
| Evidence collection fails | Review the failed command in the report |

## 12. Security and Maintenance

- Do not commit passwords, tokens, or state secrets.
- Review changes before committing them.
- Use GitHub pull requests for project changes.
- Maintain Python dependency versions.
- Review data quality after each pipeline execution.
- Monitor database and backup health.
- Review the control matrix and risk register regularly.
- Do not treat synthetic results as real business data.

## 13. Related Documentation

- data-science/DATA.md
- data-science/report.md
- data-science/TOOL-VERSIONS.txt
- docs/control-matrix.md
- docs/risk-register.md
- docs/qa-report-final.md
- ../week-7/README.md
- ../week-8/README.md
- ../week-9/README.md

## 14. Rebuild Verification

A fresh Ubuntu VM rebuild is required to confirm
that the project can be reproduced from the repository.

Any missing instructions, dependency issues, or
configuration problems will be recorded in
REBUILD-GAPS.md.

Fresh VM verification remains pending.
