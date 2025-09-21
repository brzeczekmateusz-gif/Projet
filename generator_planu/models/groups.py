from dataclasses import dataclass, field
from typing import List

@dataclass
class LabGroup:
    """
    The fundamental student group unit.
    """
    id: str
    name: str
    student_count: int

    def __hash__(self):
        return hash(self.id)

@dataclass
class CompositeGroup:
    """
    A group composed of one or more lab groups.
    """
    id: str
    name: str
    lab_groups: List[LabGroup]

    @property
    def student_count(self) -> int:
        return sum(g.student_count for g in self.lab_groups)

    def __hash__(self):
        return hash(self.id)

@dataclass
class StudentPopulation:
    """
    Defines all the groups for a specific field of study and semester.
    e.g., 5th semester of Energy, EŹO specialization
    """
    id: str
    name: str # e.g., "5 sem. Energetyka, stacjonarnie, EŹO"

    # All groups are defined here
    lecture_groups: List[CompositeGroup] = field(default_factory=list)
    lab_groups: List[LabGroup] = field(default_factory=list)
    project_groups: List[CompositeGroup] = field(default_factory=list)
    seminar_groups: List[CompositeGroup] = field(default_factory=list)
