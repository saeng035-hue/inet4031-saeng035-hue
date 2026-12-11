
from pathlib import Path
import math
import pandas as pd
import matplotlib

# Use a non-interactive backend for the Ubuntu server.
matplotlib.use("Agg")

import matplotlib.pyplot as plt
from scipy.stats import linregress

# Locate the project output folder.
output = Path(__file__).resolve().parent / "output"
output.mkdir(exist_ok=True)

# Load the synthetic ticket dataset.
df = pd.read_csv(output / "tickets.csv")

df["created_at"] = pd.to_datetime(
    df["created_at"], utc=True
)

df["resolution_hours"] = pd.to_numeric(
    df["resolution_hours"], errors="coerce"
)

closed = df[df["status"] == "closed"].copy()

# ---------------------------------------
# 1. Data quality validation
# ---------------------------------------

days_covered = (
    df["created_at"].max() -
    df["created_at"].min()
).days

checks = [
    ("Total tickets", len(df), len(df) >= 10000),
    ("Days covered", days_covered, days_covered >= 90),
    ("Missing categories",
     df["category"].isna().sum(),
     df["category"].isna().sum() == 0),
    ("Closed tickets missing resolution",
     closed["resolution_hours"].isna().sum(),
     closed["resolution_hours"].isna().sum() == 0),
    ("Duplicate IDs",
     df["id"].duplicated().sum(),
     df["id"].duplicated().sum() == 0),
    ("Negative resolution hours",
     (closed["resolution_hours"] < 0).sum(),
     (closed["resolution_hours"] < 0).sum() == 0)
]

quality = pd.DataFrame(
    checks,
    columns=["check", "result", "passed"]
)

quality["status"] = quality["passed"].map(
    {True: "PASS", False: "FAIL"}
)

quality.to_csv(
    output / "data_quality.csv", index=False
)

if not quality["passed"].all():
    raise ValueError("Data quality validation failed.")

# ---------------------------------------
# 2. Weekly incident volume
# ---------------------------------------

weekly = (
    df.set_index("created_at")
    .resample("W-SUN")
    .size()
    .reset_index(name="ticket_count")
)

weekly = weekly.rename(
    columns={"created_at": "week_ending"}
)

weekly.to_csv(
    output / "weekly_volume.csv", index=False
)

# ---------------------------------------
# 3. Resolution time by category
# ---------------------------------------

resolution = (
    closed.groupby("category")["resolution_hours"]
    .agg(
        closed_tickets="count",
        median_hours="median",
        p90_hours=lambda x: x.quantile(0.90)
    )
    .reset_index()
    .round(2)
)

resolution.to_csv(
    output / "resolution_by_category.csv",
    index=False
)

# ---------------------------------------
# 4. Ticket counts by category
# ---------------------------------------

categories = (
    df["category"]
    .value_counts()
    .rename_axis("category")
    .reset_index(name="ticket_count")
)

categories["percentage"] = (
    categories["ticket_count"] / len(df) * 100
).round(2)

categories.to_csv(
    output / "category_counts.csv", index=False
)

# ---------------------------------------
# 5. Chart: Weekly volume trend
# ---------------------------------------

plt.figure(figsize=(10, 5))

plt.plot(
    weekly["week_ending"],
    weekly["ticket_count"],
    marker="o",
    color="#7A0019"
)

plt.title("Weekly Support Ticket Volume")
plt.xlabel("Week Ending (UTC)")
plt.ylabel("Number of Tickets")
plt.xticks(rotation=45)
plt.grid(alpha=0.3)
plt.tight_layout()

plt.savefig(
    output / "volume_trend.png", dpi=150
)

plt.close()

# ---------------------------------------
# 6. Chart: Resolution time distribution
# ---------------------------------------

plt.figure(figsize=(9, 5))

plt.hist(
    closed["resolution_hours"],
    bins=30,
    color="#7A0019",
    edgecolor="white"
)

plt.title("Closed Ticket Resolution Time Distribution")
plt.xlabel("Resolution Time (Hours)")
plt.ylabel("Number of Closed Tickets")
plt.tight_layout()

plt.savefig(
    output / "resolution_distribution.png", dpi=150
)

plt.close()

# ---------------------------------------
# 7. Chart: Busiest categories
# ---------------------------------------

plt.figure(figsize=(9, 5))

plt.bar(
    categories["category"],
    categories["ticket_count"],
    color="#7A0019"
)

plt.title("Support Tickets by Category")
plt.xlabel("Ticket Category")
plt.ylabel("Number of Tickets")
plt.tight_layout()

plt.savefig(
    output / "busiest_categories.png", dpi=150
)

plt.close()

# ---------------------------------------
# 8. Statistical trend analysis
# ---------------------------------------

# Exclude boundary weeks because they
# may contain fewer than seven days.
full_weeks = weekly.iloc[1:-1].copy()

trend = linregress(
    range(len(full_weeks)),
    full_weeks["ticket_count"]
)

if trend.pvalue < 0.05:
    direction = (
        "increasing" if trend.slope > 0
        else "decreasing"
    )
    interpretation = (
        f"The synthetic dataset shows a statistically "
        f"significant {direction} weekly ticket trend."
    )
else:
    interpretation = (
        "The analysis does not show a statistically "
        "significant weekly ticket trend."
    )

statistics = (
    "STATISTICAL TREND ANALYSIS\n"
    "--------------------------\n"
    f"Complete weeks analyzed: {len(full_weeks)}\n"
    f"Slope: {trend.slope:.2f} tickets per week\n"
    f"P-value: {trend.pvalue:.6g}\n"
    f"R-squared: {trend.rvalue ** 2:.4f}\n"
    f"Interpretation: {interpretation}\n"
    "Note: The trend was intentionally simulated "
    "and is not evidence of real company growth.\n"
)

(output / "statistical_check.txt").write_text(
    statistics
)

# ---------------------------------------
# 9. Staffing estimate
# ---------------------------------------

# Estimate average arrivals during each
# weekday hour, including zero-ticket hours.
hourly = (
    df.set_index("created_at")
    .resample("h")
    .size()
)

weekday_hours = hourly[
    (hourly.index.dayofweek < 5) &
    (hourly.index.normalize() >
     df["created_at"].min().normalize()) &
    (hourly.index.normalize() <
     df["created_at"].max().normalize())
]

hour_profile = weekday_hours.groupby(
    weekday_hours.index.hour
).mean()

peak_hour = int(hour_profile.idxmax())
peak_arrivals = float(hour_profile.max())

# Assumptions, not measured handling times.
handling_minutes = 30
utilization = 0.75

workload = (
    peak_arrivals *
    (handling_minutes / 60) /
    utilization
)

agents = math.ceil(workload)
growth_agents = math.ceil(workload * 1.20)

staffing = (
    "STAFFING ESTIMATE\n"
    "-----------------\n"
    f"Peak weekday hour (UTC): {peak_hour:02d}:00\n"
    f"Average peak-hour arrivals: {peak_arrivals:.2f}\n"
    f"Assumed handling time: {handling_minutes} minutes\n"
    f"Assumed utilization: {utilization:.0%}\n"
    "Current agents: 6\n"
    f"Estimated concurrent agents needed: {agents}\n"
    f"Agents needed with 20% growth: {growth_agents}\n"
    "Note: This estimates concurrent peak-hour "
    "coverage, not total employee headcount.\n"
)

(output / "staffing_estimate.txt").write_text(
    staffing
)

# ---------------------------------------
# 10. Display results
# ---------------------------------------

print("\nDATA QUALITY RESULTS")
print(quality.to_string(index=False))

print("\nWEEKLY TICKET VOLUME")
print(weekly.to_string(index=False))

print("\nRESOLUTION TIME BY CATEGORY")
print(resolution.to_string(index=False))

print("\nTICKETS BY CATEGORY")
print(categories.to_string(index=False))

print("\n" + statistics)
print(staffing)

print("SUCCESS: All analysis outputs generated.")
print(f"Output folder: {output}")
