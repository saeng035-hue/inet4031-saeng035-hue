
# INET 4031 – Individual Capstone Project

**Student:** Phitchapha  
**Organization:** Harborlight Logistics  
**Project Track:** Applied Data Science  
**Semester:** Fall 2026

## Project Overview

This repository contains coursework and the individual
Applied Data Science capstone project for INET 4031.

The capstone focuses on analyzing support ticket data
to understand incident patterns, resolution times,
and staffing requirements for Harborlight Logistics.

The project builds on the infrastructure, security,
monitoring, and database recovery work completed
during previous course labs.

## Project Objectives

- Generate a reproducible synthetic support ticket dataset.
- Validate data quality and completeness.
- Analyze weekly incident volume.
- Identify the most common incident categories.
- Calculate median and P90 resolution times.
- Perform statistical trend analysis.
- Estimate staffing requirements.
- Document security controls and operational risks.
- Verify project reproducibility.

## Technologies Used

- Ubuntu Linux
- VirtualBox
- Kubernetes (k3s)
- OpenTofu
- PostgreSQL
- Prometheus
- Python
- pandas
- Matplotlib
- SciPy
- Git and GitHub

## Capstone Results

| Metric | Result |
|---|---|
| Total synthetic tickets | 10,003 |
| Dataset coverage | 136 days |
| Data quality checks | 6 of 6 passed |
| Most common category | Network |
| Network tickets | 3,002 |
| Weekly trend slope | 10.97 tickets per week |
| Current peak-hour staffing estimate | 6 concurrent agents |
| Staffing with 20% growth | 7 concurrent agents |
| Documented controls | 22 |
| Documented risks | 16 |
| Failed evidence collection commands | 0 |

These results are based on synthetic data and
documented staffing assumptions. They do not
represent verified real-world company activity.

## Quick Start

Clone the repository:

    git clone https://github.com/saeng035-hue/inet4031-saeng035-hue.git

Enter the repository:

    cd inet4031-saeng035-hue

During development, select the capstone branch:

    git checkout week11-kickoff

After approval and merge, use the master branch.

Install Python dependencies:

    sudo apt update
    sudo apt install -y python3 python3-venv python3-pip

Create the Python environment:

    python3 -m venv ~/data-science-venv

Install the required libraries:

    ~/data-science-venv/bin/pip install -r capstone/data-science/requirements.txt

Run the analysis pipeline:

    bash capstone/data-science/run_pipeline.sh

Review data quality:

    cat capstone/data-science/output/data_quality.csv

For complete installation and infrastructure
instructions, refer to the capstone runbook.

## Capstone Documentation

| Document | Description |
|---|---|
| [Final Business Report](capstone/data-science/report.md) | Analysis findings and staffing recommendations |
| [Data Documentation](capstone/data-science/DATA.md) | Dataset source, methodology, and limitations |
| [Runbook](capstone/data-science/RUNBOOK.md) | Installation, operation, and troubleshooting |
| [Architecture](capstone/data-science/ARCHITECTURE.md) | Infrastructure and data science architecture |
| [Control Matrix](capstone/docs/control-matrix.md) | Security and operational controls |
| [Risk Register](capstone/docs/risk-register.md) | Risk assessment and mitigation |
| [QA Report](docs/qa-report-final.md) | Testing and verification results |
| [Rebuild Gaps](capstone/data-science/REBUILD-GAPS.md) | Fresh VM rebuild results and troubleshooting |
| [Final Retrospective](docs/final-sprint-retrospective.md) | Individual project reflection |
| [Evidence Script](capstone/scripts/collect_evidence.sh) | Repeatable evidence collection |
| [Analysis Outputs](capstone/data-science/output/) | Generated datasets, tables, and charts |

## Evidence Collection

After configuring the infrastructure and Python
environment, run:

    bash capstone/scripts/collect_evidence.sh

The script collects technical verification results.

Review generated evidence for sensitive information
before sharing or committing it.

## Security and Data Privacy

The project uses synthetic data and does not
require real customer information.

Infrastructure security controls and known
limitations are documented in the control matrix
and risk register.

Passwords, tokens, and sensitive infrastructure
state files must not be committed to GitHub.

## Project Status

- Week 11: Dataset, controls, risks, and evidence
  collection implemented.
- Week 12: Data science pipeline implemented and tested.
- Week 13: Final documentation and rebuild verification
  in progress.
- Week 14: Final presentation and recorded rebuild pending.

Fresh VM verification confirmed successful data science pipeline reproduction, PostgreSQL readiness, web application health, Prometheus monitoring, and manual database backup. Automatic backups were successfully verified. Final documentation review is in progress.

## Conclusion

This project demonstrates how data science can
support IT service management and staffing decisions
through reproducible analysis, data validation,
statistical testing, and documented recommendations.
