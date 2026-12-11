
import csv
import random
import math
from datetime import datetime, timedelta, timezone
from pathlib import Path

# Fixed seed makes the dataset reproducible.
random.seed(4031)

output = Path(__file__).parent / "output"
output.mkdir(exist_ok=True)

TOTAL_TICKETS = 10003

start_date = datetime(2026, 7, 1, tzinfo=timezone.utc)
end_date = datetime(2026, 11, 15, tzinfo=timezone.utc)

# Categories and their relative ticket volumes.
categories = [
    "Network",
    "Database",
    "Application",
    "Security",
    "Hardware"
]

category_weights = [30, 15, 25, 10, 20]

# Typical resolution hours for each category.
typical_hours = {
    "Network": 6,
    "Database": 12,
    "Application": 4,
    "Security": 18,
    "Hardware": 8
}

# Build a list of dates with increasing ticket volume.
days = []
day_weights = []

total_days = (end_date - start_date).days

for day_number in range(total_days):
    day = start_date + timedelta(days=day_number)

    # Gradually increase incident volume over time.
    growth = 1 + 0.60 * day_number / total_days

    # Weekdays are busier than weekends.
    weekday_weight = 1.0 if day.weekday() < 5 else 0.30

    days.append(day)
    day_weights.append(growth * weekday_weight)

# More incidents arrive during assumed business hours (UTC).
hour_weights = [
    1, 1, 1, 1, 1, 1,
    2, 4, 8, 10, 10, 9,
    8, 10, 10, 9, 8, 5,
    3, 2, 2, 1, 1, 1
]

file_path = output / "tickets.csv"

with file_path.open("w", newline="") as file:
    writer = csv.writer(file)

    writer.writerow([
        "id",
        "category",
        "status",
        "created_at",
        "resolved_at",
        "resolution_hours"
    ])

    for ticket_id in range(1, TOTAL_TICKETS + 1):

        day = random.choices(
            days,
            weights=day_weights
        )[0]

        hour = random.choices(
            range(24),
            weights=hour_weights
        )[0]

        created = day + timedelta(
            hours=hour,
            minutes=random.randint(0, 59),
            seconds=random.randint(0, 59)
        )

        category = random.choices(
            categories,
            weights=category_weights
        )[0]

        # Most older tickets are closed.
        age_days = (end_date - created).total_seconds() / 86400

        if age_days > 14:
            close_probability = 0.95
        elif age_days > 7:
            close_probability = 0.85
        else:
            close_probability = 0.55

        # Resolution times are skewed:
        # most tickets close quickly, but some take longer.
        hours = round(
            min(
                168,
                max(
                    0.25,
                    random.lognormvariate(
                        math.log(typical_hours[category]),
                        0.8
                    )
                )
            ),
            2
        )

        resolved = created + timedelta(hours=hours)

        if (
            random.random() < close_probability
            and resolved <= end_date
        ):
            status = "closed"
            resolved_at = resolved.isoformat()
        else:
            status = "open"
            resolved_at = ""
            hours = ""

        writer.writerow([
            ticket_id,
            category,
            status,
            created.isoformat(),
            resolved_at,
            hours
        ])

print(f"Created {file_path}")
print(f"Total synthetic tickets: {TOTAL_TICKETS}")
print("Dataset includes simulated workload patterns.")
