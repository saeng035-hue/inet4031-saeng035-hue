
# Harborlight Logistics
## Applied Data Science Architecture

## 1. Overview

The capstone uses an Ubuntu virtual machine hosted
through VirtualBox.

The existing infrastructure includes Kubernetes,
OpenTofu, the StatusTracker web application,
PostgreSQL, Prometheus, and automated database backups.

The Applied Data Science component runs independently
on the Ubuntu VM using Python and synthetic CSV data.

## 2. Architecture Diagram

```mermaid
flowchart TD
    A[Windows Host Computer] --> B[VirtualBox Ubuntu VM]
    G[GitHub Repository] --> B
    B --> C[OpenTofu]
    C --> D[k3s Kubernetes Cluster]

    D --> E[StatusTracker Web Application]
    E --> F[PostgreSQL Database]

    D --> H[Prometheus Monitoring]
    F --> I[PostgreSQL Exporter]
    I --> H

    B --> J[Cron Backup Job]
    F --> J
    J --> K[Local Database Backups]

    B --> L[Python Virtual Environment]
    L --> M[Synthetic Data Generator]
    M --> N[Synthetic Tickets CSV]
    N --> O[Data Analysis Pipeline]
    O --> P[Data Quality Checks]
    O --> Q[Summary Tables and Charts]
    O --> R[Statistical Analysis]
    O --> S[Staffing Estimate]

    P --> T[Final Business Report]
    Q --> T
    R --> T
    S --> T

    B --> U[Evidence Collection Script]
    U --> V[Evidence Report]
```

## 3. Architecture Components

| Component | Responsibility |
|---|---|
| Windows Host | Provides the physical computing environment |
| VirtualBox | Hosts the Ubuntu virtual machine |
| Ubuntu VM | Runs infrastructure and analysis tools |
| GitHub | Stores project code and documentation |
| OpenTofu | Manages infrastructure configuration |
| k3s | Runs Kubernetes workloads |
| StatusTracker | Provides the support ticket application |
| PostgreSQL | Stores application ticket records |
| PostgreSQL Exporter | Exposes database metrics |
| Prometheus | Collects infrastructure and database metrics |
| Cron | Schedules automated database backups |
| Python | Generates and analyzes synthetic ticket data |
| pandas | Processes and summarizes data |
| Matplotlib | Generates analytical charts |
| SciPy | Performs statistical trend analysis |
| Evidence Script | Collects technical verification results |

## 4. Data Flow

1. The Python generator creates 10,003 synthetic
   support tickets using a fixed random seed.
2. The generated records are saved in tickets.csv.
3. The analysis pipeline validates data quality.
4. Validated data is used to calculate weekly volume,
   category counts, and resolution statistics.
5. Charts and statistical results are generated.
6. Staffing requirements are calculated using
   documented assumptions.
7. Findings are summarized in the final business report.

The synthetic dataset is separate from the live
PostgreSQL database. The pipeline does not extract
production tickets or real customer information.

## 5. Security Architecture

The existing infrastructure includes:

- Non-root web container configuration.
- Privilege escalation restrictions.
- Linux capability restrictions.
- CPU and memory resource limits.
- NetworkPolicy restrictions.
- Pull request security scanning.
- Manual approval of destructive infrastructure changes.
- Restricted permissions for sensitive files.

These controls are documented in the control matrix.
Their current effectiveness must be verified separately.

## 6. Monitoring and Recovery

Prometheus collects infrastructure and PostgreSQL
exporter metrics.

Database backups are scheduled every five minutes,
with the newest 12 backups retained.

The evidence collection script gathers environment
health, security settings, backup checks, and
data science results.

## 7. Architecture Limitations

- Infrastructure operates on a single Ubuntu VM.
- Database backups are stored on the same VM.
- The analysis uses synthetic rather than real data.
- Prometheus does not provide the ticket arrival
  and handling data required for staffing analysis.
- Fresh VM testing successfully reproduced all data science outputs.
- The supporting infrastructure was successfully deployed on the fresh Ubuntu VM.
- PostgreSQL storage ownership was corrected to UID and GID 999.
- The TA-approved PostgreSQL AppArmor exception resolved the database startup restriction.
- PostgreSQL readiness, web application health, Prometheus monitoring, and manual database backup were successfully verified.
- The AppArmor exception applies only to PostgreSQL and reduces its security confinement. This limitation must be reviewed before production use.

## 8. Conclusion

The architecture separates infrastructure operations
from the Applied Data Science pipeline.

This design allows the analysis to run independently
without modifying the application database.

The project provides a repeatable approach to data
validation, incident analysis, staffing estimation,
and technical evidence collection.
