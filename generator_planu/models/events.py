from dataclasses import dataclass

# Import models using TYPE_CHECKING to avoid circular dependencies
from typing import TYPE_CHECKING
if TYPE_CHECKING:
    from .courses import Course
    from .persons import Teacher
    from .rooms import Room
    from .calendar import TimeSlot

@dataclass
class ScheduledEvent:
    """
    Represents a single, scheduled event in the calendar.
    This is the output of the scheduling process for one course instance.
    """
    id: str
    course: 'Course'
    teacher: 'Teacher'
    room: 'Room'
    time_slot: 'TimeSlot'

    def __hash__(self):
        return hash(self.id)
