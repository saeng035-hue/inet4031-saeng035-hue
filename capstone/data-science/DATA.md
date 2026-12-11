
# Data Documentation

## Project Overview

The Applied Data Science capstone focuses on analyzing IT
support tickets for Harborlight Logistics. The goal is to
understand ticket volume, resolution times, and staffing needs
for the Operations Support Desk.

## Data Source

The dataset is generated using Python and stored in
output/tickets.csv. The analysis runs directly on the CSV file
instead of modifying the existing PostgreSQL database.

All records are synthetic. No real customer information,
personal information, or confidential company data is used.

## Dataset Information

- Total records: 10,003
- Start date: July 1, 2026
- End date: November 14, 2026
- Date coverage: 136 elapsed days
- Closed tickets: 9,182
- Open tickets: 821
- Random seed: 4031
- Time zone: UTC

## Data Dictionary

| Column | Description |
|---|---|
| id | Unique ticket identifier |
| category | Type of support incident |
| status | Open or closed ticket |
| created_at | Ticket creation timestamp in UTC |
| resolved_at | Ticket resolution timestamp in UTC |
| resolution_hours | Total elapsed hours to resolve a closed ticket |

## Category Design

Five incident categories are included in the dataset.

| Category | Generation Weight | Actual Tickets |
|---|---:|---:|
| Network | 30% | 3002 |
| Application | 25% | 2454 |
| Hardware | 20% | 2045 |
| Database | 15% | 1458 |
| Security | 10% | 1044 |

Categories are assigned during synthetic data generation.
The weights are assumptions used to simulate different
support workloads.

## Ticket Volume Design

The generator gradually increases ticket volume over time.
Weekdays receive more tickets than weekends, and selected
business hours receive more tickets than overnight hours.

The daily growth weighting increases gradually by
approximately 60% across the generation period.

These patterns were intentionally introduced to create a
meaningful dataset for testing the analysis pipeline.

## Resolution Time Design

Resolution times are generated using a lognormal distribution
to simulate shorter common incidents and longer complex
incidents.

| Category | Typical Generated Hours |
|---|---:|
| Application | 4 |
| Network | 6 |
| Hardware | 8 |
| Database | 12 |
| Security | 18 |

Generated resolution times are limited to between 0.25
and 168 hours.

Older tickets have a higher probability of being closed.
Open tickets do not have a resolution timestamp or
resolution duration.

## Data Quality Results

| Validation Check | Result | Status |
|---|---:|---|
| Minimum 10,000 tickets | 10003 | PASS |
| Minimum 90 days | 136 | PASS |
| Missing categories | 0 | PASS |
| Closed tickets missing resolution | 0 | PASS |
| Duplicate ticket IDs | 0 | PASS |
| Negative resolution hours | 0 | PASS |

The validation results are saved in output/data_quality.csv.

## Data Reproducibility

The dataset uses a fixed random seed of 4031.

From the capstone directory, run:

    ./data-science/run_pipeline.sh

This command regenerates the dataset, validates the data,
and produces the analysis tables, charts, statistical
results, and staffing estimate.

The generator overwrites its synthetic CSV instead of
appending duplicate records.

## Data Limitations

The dataset does not represent actual Harborlight incidents.
The increasing ticket trend, category weights, and
resolution patterns were intentionally simulated.

Resolution time measures how long a ticket remains open,
not the amount of time an agent actively works on it.

The staffing model assumes 30 minutes of active handling
time per ticket and 75% agent utilization.

The PostgreSQL database and Prometheus environment are
separate from this CSV analysis. Their historical metrics
are not used to calculate the staffing recommendation.

Real incident records, measured handling times, work
schedules, and service-level requirements would be needed
before making an actual hiring decision.

## Conclusion

The dataset meets the minimum size, date coverage,
category completeness, and resolution completeness
requirements. It provides a reproducible foundation for
testing the Applied Data Science analysis pipeline.
