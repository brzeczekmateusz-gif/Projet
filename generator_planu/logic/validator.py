from typing import List, Dict, Tuple

# Import models using TYPE_CHECKING to avoid circular dependencies if validator needs to be used elsewhere
from typing import TYPE_CHECKING
if TYPE_CHECKING:
    from ..models import Course, DidacticLoad, Teacher

class ValidationError(Exception):
    """Custom exception for validation errors."""
    pass

class Validator:
    """
    A class to validate the consistency of the input data before scheduling.
    """
    def __init__(self, courses: List['Course'], loads: List['DidacticLoad'], rooms: List['Room']):
        self.courses = courses
        self.loads = loads
        self.rooms = rooms
        self.errors: List[str] = []

    def run_all_checks(self):
        """Runs all validation checks and raises an error if any fail."""
        self.validate_didactic_load()
        self.validate_room_capacity()

        if self.errors:
            error_message = "\\n".join(self.errors)
            raise ValidationError(f"Data validation failed:\\n{error_message}")

        print("Data validation successful.")

    def validate_didactic_load(self):
        """
        Performs a pre-check to validate that the total hours defined for all courses
        of a subject match the sum of all didactic loads for that subject.
        """
        subject_hours: Dict[str, Dict[str, float]] = {}
        for course in self.courses:
            subject_id = course.subject.id
            course_type = course.course_type
            hours = course.total_semester_hours

            subject_hours.setdefault(subject_id, {})
            subject_hours[subject_id].setdefault(course_type, 0)
            subject_hours[subject_id][course_type] += hours

        load_hours: Dict[str, Dict[str, float]] = {}
        for load in self.loads:
            subject_id = load.subject.id
            for course_type, hours in load.load.items():
                load_hours.setdefault(subject_id, {})
                load_hours[subject_id].setdefault(course_type, 0)
                load_hours[subject_id][course_type] += hours

        # Compare the two dictionaries
        all_subject_ids = set(subject_hours.keys()) | set(load_hours.keys())

        for subject_id in all_subject_ids:
            s_hours = subject_hours.get(subject_id, {})
            l_hours = load_hours.get(subject_id, {})

            if s_hours != l_hours:
                error = (
                    f"Didactic load mismatch for Subject ID '{subject_id}':\\n"
                    f"  - Total course hours: {s_hours}\\n"
                    f"  - Total load hours from teachers: {l_hours}"
                )
                self.errors.append(error)

    def validate_room_capacity(self):
        """
        Validates that for each course, at least one room of the required
        type is large enough to hold the student group.
        """
        # Create a map of room types to their max capacity
        max_capacities: Dict[str, int] = {}
        for room in self.rooms:
            room_type = room.room_type
            if room_type not in max_capacities or room.capacity > max_capacities[room_type]:
                max_capacities[room_type] = room.capacity

        for course in self.courses:
            required_type = course.required_room_type
            student_count = course.student_group.student_count

            max_capacity_for_type = max_capacities.get(required_type)

            if max_capacity_for_type is None:
                error = (
                    f"Course ID '{course.id}' requires room type '{required_type}', "
                    "but no rooms of this type exist."
                )
                self.errors.append(error)
                continue

            if student_count > max_capacity_for_type:
                error = (
                    f"Course ID '{course.id}' has {student_count} students, but the largest "
                    f"room of type '{required_type}' has capacity for only {max_capacity_for_type}."
                )
                self.errors.append(error)
