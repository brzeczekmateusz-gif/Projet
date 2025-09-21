from dataclasses import dataclass
from typing import Literal

@dataclass
class Room:
    """
    Represents a single room in the university.
    """
    id: str
    name: str
    capacity: int
    room_type: Literal['lecture', 'lab', 'computer_lab', 'seminar', 'project']

    def __hash__(self):
        return hash(self.id)
