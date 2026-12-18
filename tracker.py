# New Year's Resolution Tracker
#
# My plan:
# 1. Count unique days for each resolution.
# 2. Calculate daily streaks using consecutive dates.
# 3. Add monthly streak freezes.
# 4. Calculate weekly goals.
# 5. Clean messy check-in logs and create reports.
#
# Bonus goal: Add an interactive menu for tracking habits.

def days_done(checkins, resolution):
    unique_days = set()

    for date, habit in checkins:
        if habit == resolution:
            unique_days.add(date)

    return len(unique_days)