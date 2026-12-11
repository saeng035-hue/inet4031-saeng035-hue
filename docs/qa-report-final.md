
# Capstone QA Test Report
## Applied Data Science – Harborlight Logistics

## 1. Purpose

The purpose of this report is to verify that the Applied
Data Science capstone meets its technical requirements.
Testing focuses on data quality, analysis accuracy,
output generation, reproducibility, and environment
readiness.

## 2. Week 11 – Environment Verification

The following results were recorded during Week 11.

| Test Case | Expected Result | Actual Result | Status |
|---|---|---|---|
| Kubernetes node | Node is ready | Ready | PASS |
| Kubernetes deployments | Deployments are ready | 9/9 ready | PASS |
| Application health | Application is healthy | OK | PASS |
| Prometheus health | Monitoring is healthy | Healthy | PASS |

## 3. Week 12 – Data Quality Testing

Testing date: December 10, 2026

| Test ID | Test Case | Expected Result | Actual Result | Status |
|---|---|---|---|---|
| QA-01 | Dataset row count | At least 10,000 records | 10,003 records | PASS |
| QA-02 | Date coverage | At least 90 days | 136 days | PASS |
| QA-03 | Category completeness | Zero missing categories | 0 missing | PASS |
| QA-04 | Resolution completeness | Zero missing closed ticket durations | 0 missing | PASS |
| QA-05 | Duplicate records | Zero duplicate IDs | 0 duplicates | PASS |
| QA-06 | Resolution duration | Zero negative durations | 0 negative values | PASS |
| QA-07 | Data quality report | CSV report generated | data_quality.csv created | PASS |

## 4. Week 12 – Analysis Testing

| Test ID | Test Case | Expected Result | Actual Result | Status |
|---|---|---|---|---|
| QA-08 | Weekly ticket volume | Weekly CSV generated | 20 weekly records | PASS |
| QA-09 | Resolution analysis | Median and p90 calculated | Results for all 5 categories | PASS |
| QA-10 | Category ranking | Categories ranked by volume | Network ranked first with 3,002 tickets | PASS |
| QA-11 | Volume chart | PNG generated | volume_trend.png created | PASS |
| QA-12 | Resolution chart | PNG generated | resolution_distribution.png created | PASS |
| QA-13 | Category chart | PNG generated | busiest_categories.png created | PASS |
| QA-14 | Statistical analysis | Numeric slope and p-value | Slope 10.97, p-value 5.49239e-11 | PASS |
| QA-15 | Staffing calculation | Current workload estimate | 6 concurrent agents | PASS |
| QA-16 | Growth scenario | Calculate staffing with 20% growth | 7 concurrent agents | PASS |
| QA-17 | Pipeline execution | Complete without errors | Pipeline completed successfully | PASS |
| QA-18 | Output generation | All 10 expected files created | 10 files generated | PASS |

## 5. Statistical Verification

The regression analysis used 18 complete weeks.
The first and last partial weeks were excluded.

- Weekly growth slope: 10.97 tickets per week
- P-value: 5.49239e-11
- R-squared: 0.9363

The results show a statistically significant increasing
trend within the synthetic dataset. This trend was
intentionally introduced during data generation.

## 6. Staffing Verification

The staffing estimate uses the following assumptions:

- Average peak-hour arrivals: 8.45 tickets per hour
- Peak weekday hour: 10:00 UTC
- Active handling time: 30 minutes per ticket
- Agent utilization: 75%
- Current support agents: 6

Current workload calculation:

8.45 x 0.5 / 0.75 = 5.63

Rounded up: 6 concurrent agents.

20% growth calculation:

8.45 x 1.20 x 0.5 / 0.75 = 6.76

Rounded up: 7 concurrent agents.

These calculations estimate concurrent peak-hour coverage,
not the total number of employees required for all shifts.

## 7. Reproducibility Testing

The complete pipeline was executed using:

    ./data-science/run_pipeline.sh

The pipeline successfully regenerated the synthetic
dataset and produced the quality report, analysis tables,
charts, statistical results, and staffing estimate.

The reported results matched the earlier analysis run.

The generator uses a fixed random seed of 4031.

## 8. Evidence and Output Files

The generated files are located in data-science/output/.

| Evidence File | Purpose |
|---|---|
| tickets.csv | Synthetic ticket dataset |
| data_quality.csv | Data quality validation |
| weekly_volume.csv | Weekly ticket volume |
| resolution_by_category.csv | Median and p90 resolution times |
| category_counts.csv | Ranked incident categories |
| volume_trend.png | Weekly volume visualization |
| resolution_distribution.png | Resolution time visualization |
| busiest_categories.png | Category volume visualization |
| statistical_check.txt | Statistical test results |
| staffing_estimate.txt | Staffing and growth calculations |

## 9. Week 13 – Final Verification

The following tests will be completed before final
submission.

| Test ID | Test Case | Status |
|---|---|---|
| QA-19 | Visual inspection of all three charts | PASS |
| QA-20 | Final environment health verification | PASS |
| QA-21 | Fresh VM rebuild using repository instructions | PASS WITH CORRECTIONS |
| QA-22 | Dependency installation on fresh VM | PASS |
| QA-23 | Pipeline execution on fresh VM | PASS |
| QA-24 | Rebuilt output comparison | PASS |
| QA-25 | Final documentation verification | PASS |

## 10. Limitations

The dataset contains synthetic records rather than
actual company ticket activity. Ticket growth, category
distribution, and resolution patterns were intentionally
simulated.

Resolution duration is different from active handling
time. The staffing calculation uses assumed handling
time and utilization rather than measured agent activity.

The test results confirm technical functionality and
data completeness, not real-world business accuracy.

## 11. Conclusion

The Week 11 environment checks and Week 12 technical
tests were successful. The analysis pipeline generated
all expected outputs and produced a staffing estimate
for the current simulated workload and a 20% growth
scenario.

Final environment verification, fresh VM rebuild testing,
and documentation review remain pending for Week 13.

## Week 13 – Fresh VM Rebuild Verification

Date: December 11, 2026
Environment: INET4031-Rebuild
Operating System: Ubuntu 26.04.1 LTS

| Test Case | Actual Result | Status |
|---|---|---|
| Fresh VM installation | Ubuntu installed successfully | PASS |
| Repository retrieval | week11-kickoff branch cloned | PASS |
| Python dependencies | Successfully installed | PASS |
| Data science pipeline | All 10 output files generated | PASS |
| Output comparison | No tracked output differences detected | PASS |
| Staffing analysis | Results match original analysis | PASS |
| Docker image build | Application image built successfully | PASS |
| Kubernetes node | Node Ready | PASS |
| Persistent storage | Database PVC Bound | PASS |
| Database exporter | 1/1 Running | PASS |
| PostgreSQL readiness | 0/1 Ready after retry | FAIL |
| Web application | Deployment incomplete | BLOCKED |
| Prometheus verification | Not completed | NOT TESTED |
| Full infrastructure rebuild | Partially successful | PARTIAL |

### Final Rebuild Assessment

The data science pipeline was successfully reproduced
on a fresh Ubuntu VM using the GitHub repository.

The infrastructure rebuild was partially successful.
PostgreSQL failed its readiness check, preventing the
complete application deployment.

The identified issues and troubleshooting steps are
documented in REBUILD-GAPS.md. The original VM was
preserved.

## 12. Final Infrastructure Retest

**Date:** December 11, 2026

**Environment:** INET4031-Rebuild

Following troubleshooting and TA-approved configuration changes, the previously unsuccessful infrastructure components were retested.

| Test Case | Actual Result | Status |
|---|---|---|
| OpenTofu validation | Configuration validated successfully | PASS |
| PostgreSQL storage permissions | Ownership corrected to 999:999 | PASS |
| PostgreSQL readiness | Accepting connections on port 5432 | PASS |
| AppArmor exception | PostgreSQL profile reported unconfined | PASS |
| OpenTofu deployment | Deployment completed successfully | PASS |
| Kubernetes deployments | All three deployments ready | PASS |
| Web application | Health check successful | PASS |
| Prometheus | Monitoring pods ready | PASS |
| Database exporter | Metric returned 1 | PASS |
| Manual backup | Database dump created at 21:14 UTC | PASS |
| Automatic backup | Scheduled backup completed at 21:20 UTC | PASS |
| Backup permissions | Database dump files restricted to owner | PASS |
| Database restore | Not performed on rebuild VM | NOT TESTED |
| Second clean rebuild | Not performed after corrections | NOT TESTED |

### Final Assessment

The initial infrastructure failures were resolved through storage permission corrections and a TA-approved PostgreSQL AppArmor exception.

The fresh VM successfully reproduced the data science outputs and supporting infrastructure. The web application, database, monitoring, and scheduled backups were operational.

The original VM was preserved throughout testing. The AppArmor exception reduces PostgreSQL security confinement and remains a documented security limitation.

The analysis results are based on synthetic data and should not be interpreted as actual company performance.