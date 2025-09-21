from dataclasses import dataclass, field
from typing import List
from datetime import date

@dataclass
class TimeSlot:
    """
    Represents a time slot on a given day.
    Using string for time for now, will be parsed into datetime objects in the logic layer.
    """
    day_of_week: str  # e.g., "Monday"
    start_time: str   # e.g., "08:30"
    end_time: str     # e.g., "10:00"

    def __repr__(self):
        return f"{self.day_of_week} {self.start_time}-{self.end_time}"

@dataclass
class OrganizationalEvent:
    """
    Represents an event like a department meeting that blocks time.
    """
    name: str
    time_slot: TimeSlot

@dataclass
class SemesterCalendar:
    """
    Defines the overall calendar for the semester.
    """
    start_date: date
    end_date: date
    working_days: List[str] # e.g., ["Monday", "Tuesday", "Wednesday", "Thursday", "Friday"]

    # Holidays or other non-working days within the semester can also be events
    events: List[OrganizationalEvent] = field(default_factory=list)

    @property
    def total_weeks(self) -> int:
        """Calculates the total number of weeks in the semester."""
        return (self.end_date - self.start_date).days // 7
