from dataclasses import dataclass, field
from typing import Optional, Dict, Tuple, List, Literal

@dataclass
class TeacherPreferences:
    """
    Represents scheduling preferences for a teacher.
    """
    # e.g., {"Monday": [("08:00", "12:00"), ("14:00", "16:00")]}
    availability: Dict[str, List[Tuple[str, str]]] = field(default_factory=dict)

    # e.g., "Wednesday"
    preferred_day_off: Optional[str] = None

    # e.g., [("lecture", "lab")] for a given subject
    block_courses_preference: List[Tuple[str, str]] = field(default_factory=list)

    # e.g., {"lab": "after_lecture"}
    sequence_courses_preference: Dict[str, Literal["concurrent", "after_lecture"]] = field(default_factory=dict)

@dataclass
class Teacher:
    """
    Represents a single teacher.
    """
    id: str
    name: str
    preferences: TeacherPreferences = field(default_factory=TeacherPreferences)

    def __hash__(self):
        return hash(self.id)
