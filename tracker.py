from datetime import date, timedelta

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

######### LEVEL ONE ######################
def days_done(checkins, resolution):
    unique_days = set()

    for date, habit in checkins:
        if habit == resolution:
            unique_days.add(date)

    return len(unique_days)

##########  LEVEL TWO #######################

def daily_streaks(checkins, resolution, today):
    dates = set()

    for day, habit in checkins:
        if habit == resolution:
            dates.add(date.fromisoformat(day))

    if not dates:
        return (0, 0)

    sorted_dates = sorted(dates)

    longest = 1
    streak = 1

    for i in range(1, len(sorted_dates)):
        if sorted_dates[i] - sorted_dates[i - 1] == timedelta(days=1):
            streak += 1
        else:
            streak = 1

        longest = max(longest, streak)

    today_date = date.fromisoformat(today)
    yesterday = today_date - timedelta(days=1)

    current = 0

    if today_date in dates:
        check_date = today_date
    elif yesterday in dates:
        check_date = yesterday
    else:
        return (longest, 0)

    while check_date in dates:
        current += 1
        check_date -= timedelta(days=1)

    return (longest, current)

########## LEVEL THREE ###############
def freeze_streaks(checkins, resolution, today):
    dates = set()

    for day, habit in checkins:
        if habit == resolution:
            dates.add(date.fromisoformat(day))

    if not dates:
        return (0, 0)

    today_date = date.fromisoformat(today)
    check_date = min(dates)

    longest = 0
    current = 0
    frozen_months = set()

    while check_date <= today_date:

        if check_date in dates:
            current += 1
            longest = max(longest, current)

        elif check_date == today_date:
            pass

        else:
            month = (check_date.year, check_date.month)

            if month not in frozen_months:
                frozen_months.add(month)
            else:
                current = 0

        check_date += timedelta(days=1)

    return (longest, current)

######## LEVEL FOUR ###########

def weekly_streaks(checkins, resolution, per_week, today):
    dates = set()

    for day, habit in checkins:
        if habit == resolution:
            dates.add(date.fromisoformat(day))

    if not dates:
        return (0, 0)

    today_date = date.fromisoformat(today)

    # Finds Monday of the first week
    first_day = min(dates)
    first_monday = first_day - timedelta(days=first_day.weekday())

    # Finds Monday of the current week
    current_monday = today_date - timedelta(days=today_date.weekday())

    longest = 0
    streak = 0
    week_start = first_monday

    while week_start <= current_monday:

        week_end = week_start + timedelta(days=6)

        days_done = 0

        for day in dates:
            if week_start <= day <= week_end:
                days_done += 1

        if days_done >= per_week:
            streak += 1
            longest = max(longest, streak)

        elif week_start != current_monday:
            streak = 0

        week_start += timedelta(days=7)

    return (longest, streak)


