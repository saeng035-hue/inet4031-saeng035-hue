
# Harborlight Logistics
## Applied Data Science – Final Business Report

**Prepared by:** Phitchapha  
**Course:** INET 4031  
**Date:** December 10, 2026

## 1. Executive Summary

The purpose of this project is to help Harborlight
Logistics understand support ticket patterns and
determine whether its current staffing can support
future demand.

The analysis uses 10,003 synthetic support tickets
covering 136 days. The project examines weekly ticket
volume, incident categories, resolution times, and
staffing requirements.

The results suggest that six concurrent agents can
support the modeled peak-hour demand. However, a
20% increase in ticket arrivals would require seven
concurrent agents under the stated assumptions.

## 2. Data Quality and Methodology

The dataset was generated using Python with a fixed
random seed of 4031 to ensure reproducibility.

The data includes ticket categories, creation dates,
resolution dates, ticket status, and resolution hours.

Automated quality checks were used to verify dataset
size, date coverage, category completeness, resolution
completeness, duplicate IDs, and negative durations.

All six checks passed during pipeline testing.

Python, pandas, Matplotlib, and SciPy were used to
process the data, create visualizations, and perform
statistical analysis.

## 3. Key Findings

### Incident Categories

| Category | Tickets | Percentage |
|---|---:|---:|
| Network | 3,002 | 30.01% |
| Application | 2,454 | 24.53% |
| Hardware | 2,045 | 20.44% |
| Database | 1,458 | 14.58% |
| Security | 1,044 | 10.44% |

Network and Application incidents account for 54.54%
of all tickets. These categories should receive
particular attention when planning support coverage
and employee training.

### Resolution Time

| Category | Median Hours | P90 Hours |
|---|---:|---:|
| Application | 4.05 | 11.61 |
| Network | 5.87 | 16.10 |
| Hardware | 8.15 | 24.00 |
| Database | 12.08 | 31.50 |
| Security | 18.34 | 46.05 |

Security incidents have the longest resolution times,
followed by Database incidents.

The median represents a typical resolution time,
while P90 shows the time within which approximately
90% of closed tickets are resolved.

Although Security has the lowest ticket volume,
its longer resolution times suggest a need for
specialized support and escalation procedures.

### Weekly Ticket Trend

The statistical analysis examined 18 complete weeks.

- Weekly trend slope: 10.97 additional tickets per week
- P-value: 5.49239e-11
- R-squared: 0.9363

The results show a statistically significant increasing
trend in the synthetic dataset.

However, this growth pattern was intentionally included
in the data generation process. It does not prove that
Harborlight Logistics is experiencing actual growth.

## 4. Staffing Analysis

The busiest modeled weekday hour begins at 10:00 UTC,
with an average of 8.45 ticket arrivals per hour.

The staffing calculation assumes:

- Average active handling time: 30 minutes per ticket
- Agent utilization: 75%
- Current staffing: 6 agents

Staffing formula:

Agents needed = Hourly arrivals x Handling time
                / Agent utilization

Current demand:

8.45 x 0.5 / 0.75 = 5.63

Rounded up: 6 concurrent agents.

Demand with 20% growth:

8.45 x 1.20 = 10.14 arrivals per hour

10.14 x 0.5 / 0.75 = 6.76

Rounded up: 7 concurrent agents.

Resolution time is not the same as active handling
time. The assumed 30-minute handling time must be
validated using actual support records.

## 5. Limitations

The dataset is synthetic and does not contain real
customer information.

The analysis demonstrates a repeatable method for
evaluating support demand but cannot establish actual
company staffing requirements.

The staffing estimate represents concurrent coverage,
not total employee headcount. Employee schedules,
breaks, absences, skills, and actual handling times
must be considered before making hiring decisions.

## 6. Conclusion and Recommendations

Harborlight Logistics should maintain six concurrent
agents during the modeled peak weekday hour beginning
at 10:00 UTC and prepare for seven concurrent agents
if ticket arrivals increase by 20%.

Network and Application support should receive
priority because they represent the highest ticket
volumes. Database and Security incidents should have
access to specialized escalation support.

Before increasing permanent headcount, management
should collect actual ticket arrival rates, active
handling times, and employee availability.

The analysis pipeline should be rerun regularly using
validated operational data to support future staffing
and service improvement decisions.
