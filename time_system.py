def add_time(start, duration, starting_day=None):
    days_of_week = ["Monday", "Tuesday", "Wednesday", "Thursday", "Friday", "Saturday", "Sunday"]
    time_part, period = start.split()
    hour, minute = map(int, time_part.split(":"))
    dur_hour, dur_minute = map(int, duration.split(":"))
    if period.upper() == "PM":
        hour += 12 if hour != 12 else 0
    elif hour == 12:
        hour = 0
    total_minutes = hour * 60 + minute + dur_hour * 60 + dur_minute
    final_hour = (total_minutes // 60) % 24
    final_minute = total_minutes % 60
    days_later = total_minutes // (24 * 60)
    am_pm = "AM" if final_hour < 12 else "PM"
    hour_12 = final_hour % 12
    hour_12 = 12 if hour_12 == 0 else hour_12
    if starting_day:
        start_day_index = days_of_week.index(starting_day.capitalize())
        new_day_index = (start_day_index + days_later) % 7
        new_day = days_of_week[new_day_index]
        day_part = f", {new_day}"
    else:
        day_part = ""
    if days_later == 1:
        day_later_text = " (next day)"
    elif days_later > 1:
        day_later_text = f" ({days_later} days later)"
    else:
        day_later_text = ""
    new_time = f"{hour_12}:{str(final_minute).zfill(2)} {am_pm}{day_part}{day_later_text}"
    return new_time

add_time('15:30 AM','75:21')
    

    