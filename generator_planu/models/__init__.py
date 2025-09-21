from .rooms import Room
from .persons import Teacher, TeacherPreferences
from .calendar import SemesterCalendar, OrganizationalEvent, TimeSlot
from .groups import LabGroup, CompositeGroup, StudentPopulation
from .courses import Subject, Course, DidacticLoad
from .events import ScheduledEvent

__all__ = [
    "Room",
    "Teacher",
    "TeacherPreferences",
    "SemesterCalendar",
    "OrganizationalEvent",
    "TimeSlot",
    "LabGroup",
    "CompositeGroup",
    "StudentPopulation",
    "Subject",
    "Course",
    "DidacticLoad",
    "ScheduledEvent",
]
