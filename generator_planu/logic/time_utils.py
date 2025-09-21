from datetime import time, timedelta

def time_to_minutes(t: time) -> int:
    """Converts a time object to total minutes from midnight."""
    return t.hour * 60 + t.minute

def minutes_to_time(m: int) -> time:
    """Converts total minutes from midnight to a time object."""
    if m < 0 or m >= 24 * 60:
        raise ValueError("Minutes must be within a 24-hour day (0-1439).")
    hours, minutes = divmod(m, 60)
    return time(hour=hours, minute=minutes)

def get_time_slots(start_time: time, end_time: time, interval_minutes: int):
    """Generates time slots within a range with a given interval."""
    current_time = start_time
    while current_time < end_time:
        yield current_time
        current_minutes = time_to_minutes(current_time)
        current_time = minutes_to_time(current_minutes + interval_minutes)

def check_overlap(start1: time, end1: time, start2: time, end2: time, gap_minutes: int = 0) -> bool:
    """
    Checks if two time intervals [start1, end1) and [start2, end2) overlap.
    Includes an optional gap, e.g., for breaks between classes.
    """
    s1_minutes = time_to_minutes(start1)
    e1_minutes = time_to_minutes(end1) + gap_minutes

    s2_minutes = time_to_minutes(start2)
    e2_minutes = time_to_minutes(end2)

    # Check if one interval starts after the other one ends (considering the gap)
    # or if one interval ends before the other one starts (considering the gap)
    # The condition for NO overlap is:
    # (e1 <= s2) or (e2 <= s1)
    # So, the condition for overlap is the negation:
    # (e1 > s2) and (e2 > s1)

    # We need to adjust for the gap. The first interval effectively ends at e1 + gap.
    # So, overlap happens if max(start1, start2) < min(end1_with_gap, end2)
    return max(s1_minutes, s2_minutes) < min(e1_minutes, e2_minutes)
