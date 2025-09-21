from dataclasses import dataclass, field
from typing import List, Union, Dict

# Forward-declare types to avoid circular imports, will be imported properly for type checking
from typing import TYPE_CHECKING
if TYPE_CHECKING:
    from .persons import Teacher
    from .groups import LabGroup, CompositeGroup

@dataclass
class Subject:
    """
    Represents a subject, e.g., "WDI - Introduction to Informatics".
    """
    id: str
    name: str

    def __hash__(self):
        return hash(self.id)

@dataclass
class Course:
    """
    Represents a specific course to be scheduled, e.g., the lecture for WDI.
    """
    id: str
    subject: Subject
    course_type: str  # 'lecture', 'lab', 'project', 'seminar'

    # The specific student group taking this course
    student_group: Union['LabGroup', 'CompositeGroup']

    # Total hours required for this course over the entire semester
    total_semester_hours: float

    # List of teachers qualified to teach this course
    potential_teachers: List['Teacher']

    # The room type required for this course
    required_room_type: str

    def __hash__(self):
        return hash(self.id)

@dataclass
class DidacticLoad:
    """
    Represents the teaching load for a teacher for a specific subject.
    e.g., Dr. Kowalski has 15 hours of lecture and 30 hours of lab for WDI.
    """
    teacher: 'Teacher'
    subject: Subject
    load: Dict[str, int] = field(default_factory=dict) # e.g., {"lecture": 15, "lab": 30}
