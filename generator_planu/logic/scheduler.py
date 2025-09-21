import uuid
from typing import List, Optional, Tuple
from datetime import time, timedelta

from .time_utils import get_time_slots, check_overlap, time_to_minutes, minutes_to_time
from ..models import (
    Course, Room, Teacher, SemesterCalendar, ScheduledEvent, TimeSlot
)

# A placement is a potential assignment for one course instance
Placement = Tuple[Teacher, Room, TimeSlot]

class Scheduler:
    """
    The main scheduler class that uses a backtracking algorithm to find a valid schedule.
    """
    def __init__(self, courses: List[Course], rooms: List[Room], teachers: List[Teacher], calendar: SemesterCalendar):
        self.courses_to_schedule = courses
        self.rooms = rooms
        self.teachers = teachers
        self.calendar = calendar
        self.schedule: List[ScheduledEvent] = []
        self.break_time_minutes = 15

    def solve(self) -> Optional[List[ScheduledEvent]]:
        """
        Attempts to find a valid schedule.
        Returns the schedule if successful, otherwise None.
        """
        if self._backtrack(self.courses_to_schedule):
            print("Successfully found a schedule!")
            return self.schedule
        else:
            print("Failed to find a valid schedule.")
            return None

    def _backtrack(self, courses: List[Course]) -> bool:
        if not courses:
            return True

        course_to_place = courses[0]
        remaining_courses = courses[1:]

        possible_placements = self._find_possible_placements(course_to_place)

        # Sort placements based on a scoring heuristic (soft constraints)
        possible_placements.sort(key=self._score_placement)

        for placement in possible_placements:
            self._place_course(course_to_place, placement)

            if self._backtrack(remaining_courses):
                return True

            self._remove_course(course_to_place)

        return False

    def _find_possible_placements(self, course: Course) -> List[Placement]:
        """
        Finds all valid combinations of (teacher, room, timeslot) for a given course.
        """
        placements: List[Placement] = []

        # 1. Determine the possible durations for one instance of this course
        possible_durations = self._get_possible_durations_for_course(course)

        for duration_minutes in possible_durations:
            # 2. Iterate through potential teachers
            for teacher in course.potential_teachers:
                # 3. Iterate through suitable rooms
                suitable_rooms = [r for r in self.rooms if r.room_type == course.required_room_type and r.capacity >= course.student_group.student_count]
                for room in suitable_rooms:
                    # 4. Iterate through all possible time slots in the week
                    for day in self.calendar.working_days:
                        # This needs to be refined with teacher availability
                        day_start = time(8, 30)
                        day_end = time(20, 0)

                        for start_time in get_time_slots(day_start, day_end, 15):
                            end_time_minutes = time_to_minutes(start_time) + duration_minutes
                            if end_time_minutes > time_to_minutes(day_end):
                                continue

                            end_time = minutes_to_time(end_time_minutes)
                            time_slot = TimeSlot(day_of_week=day, start_time=start_time.strftime("%H:%M"), end_time=end_time.strftime("%H:%M"))

                            placement = (teacher, room, time_slot)
                            if self._is_placement_valid(course, placement):
                                placements.append(placement)

        return placements

    def _is_placement_valid(self, course: Course, placement: Placement) -> bool:
        """
        Checks if a placement is valid against the current schedule and all constraints.
        """
        from datetime import datetime
        teacher, room, new_time_slot_model = placement

        new_start = datetime.strptime(new_time_slot_model.start_time, "%H:%M").time()
        new_end = datetime.strptime(new_time_slot_model.end_time, "%H:%M").time()

        # 1. Check against teacher's general availability
        day = new_time_slot_model.day_of_week
        if day == teacher.preferences.preferred_day_off:
            return False

        teacher_availability_for_day = teacher.preferences.availability.get(day, [])
        is_in_availability = any(
            check_overlap(
                datetime.strptime(avail_start, "%H:%M").time(),
                datetime.strptime(avail_end, "%H:%M").time(),
                new_start,
                new_end
            ) for avail_start, avail_end in teacher_availability_for_day
        )
        if not is_in_availability and teacher_availability_for_day:
            return False

        # 2. Check against all already scheduled events
        for event in self.schedule:
            event_start = datetime.strptime(event.time_slot.start_time, "%H:%M").time()
            event_end = datetime.strptime(event.time_slot.end_time, "%H:%M").time()

            # Check for same day
            if event.time_slot.day_of_week != day:
                continue

            # Check for resource conflicts with a 15-minute break
            has_overlap = check_overlap(event_start, event_end, new_start, new_end, gap_minutes=self.break_time_minutes)
            if not has_overlap:
                continue

            # Teacher conflict
            if event.teacher.id == teacher.id:
                return False

            # Room conflict
            if event.room.id == room.id:
                return False

            # Student group conflict
            course_lab_groups = set(g.id for g in getattr(course.student_group, 'lab_groups', [course.student_group]))
            event_lab_groups = set(g.id for g in getattr(event.course.student_group, 'lab_groups', [event.course.student_group]))

            if not course_lab_groups.isdisjoint(event_lab_groups):
                return False

        # 3. Check against organizational events
        # (To be implemented)

        return True

    def _get_possible_durations_for_course(self, course: Course) -> List[int]:
        """
        Determines the possible durations (in minutes) for a single instance
        of a course. For now, it calculates a fixed weekly duration.
        The logic for dynamic lecture length will be added here.
        """
        # Simple case: fixed duration per week
        # This assumes one session per week. A more advanced version would handle
        # courses that run e.g. twice a week.
        if self.calendar.total_weeks == 0:
            return []

        # total_semester_hours is in 45-minute didactic hours.
        weekly_duration_minutes = int((course.total_semester_hours / self.calendar.total_weeks) * 45)

        # Placeholder for dynamic logic. For now, just return the average.
        # A real implementation would check course.course_type == 'lecture'
        # and return [d-15, d, d+15] etc.
        return [weekly_duration_minutes]

    def _place_course(self, course: Course, placement: Placement) -> None:
        """Adds a course to the schedule state."""
        teacher, room, time_slot = placement
        event = ScheduledEvent(
            id=str(uuid.uuid4()),
            course=course,
            teacher=teacher,
            room=room,
            time_slot=time_slot
        )
        self.schedule.append(event)
        print(f"Placed {course.id} with {teacher.name} in {room.name} at {time_slot}")

    def _remove_course(self, course: Course) -> None:
        """Removes a course from the schedule state."""
        # Find the last event added for this course and remove it
        for i in range(len(self.schedule) - 1, -1, -1):
            if self.schedule[i].course.id == course.id:
                event = self.schedule.pop(i)
                print(f"Backtracking: Removed {event.id}")
                return

    def _score_placement(self, placement: Placement) -> int:
        """
        Scores a placement based on soft constraints. Lower score is better.
        - Earlier in the day is better.
        - Satisfying teacher preferences is better.
        """
        teacher, room, time_slot = placement
        score = 0

        # Add penalty for later times to encourage early schedules
        from datetime import datetime
        start_time = datetime.strptime(time_slot.start_time, "%H:%M").time()
        score += start_time.hour * 10 + start_time.minute // 6

        # Add bonus (negative score) for satisfying preferences (placeholder)
        # e.g., check if this placement is adjacent to a preferred "blocked" course

        return score
