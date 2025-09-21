from datetime import date
from ..models import (
    Room, Teacher, TeacherPreferences, SemesterCalendar,
    LabGroup, CompositeGroup, StudentPopulation,
    Subject, Course, DidacticLoad
)

# 1. Rooms
rooms = [
    Room(id="R101", name="Sala Wykładowa 101", capacity=100, room_type='lecture'),
    Room(id="R202", name="Laboratorium Komputerowe 202", capacity=20, room_type='computer_lab'),
    Room(id="R303", name="Laboratorium Fizyczne 303", capacity=16, room_type='lab'),
]

# 2. Teachers
kowalski_prefs = TeacherPreferences(availability={"Monday": [("08:00", "12:00")], "Wednesday": [("10:00", "14:00")]})
nowak_prefs = TeacherPreferences(availability={"Tuesday": [("12:00", "16:00")], "Friday": [("09:00", "13:00")]}, preferred_day_off="Thursday")

teachers = [
    Teacher(id="T_KOW", name="Dr. Jan Kowalski", preferences=kowalski_prefs),
    Teacher(id="T_NOW", name="Prof. Anna Nowak", preferences=nowak_prefs),
]

# 3. Calendar
calendar = SemesterCalendar(
    start_date=date(2023, 10, 1),
    end_date=date(2024, 2, 15),
    working_days=["Monday", "Tuesday", "Wednesday", "Thursday", "Friday"]
)

# 4. Student Groups
lg1 = LabGroup(id="LG1", name="Lab 1", student_count=15)
lg2 = LabGroup(id="LG2", name="Lab 2", student_count=15)

lecture_group = CompositeGroup(id="CG_LEC", name="Wykład Informatyka", lab_groups=[lg1, lg2])

student_population = StudentPopulation(
    id="SP_INF_S1", name="Informatyka, Semestr 1",
    lecture_groups=[lecture_group],
    lab_groups=[lg1, lg2]
)

# 5. Subjects and Courses
subj_wdi = Subject(id="SUBJ_WDI", name="Wstęp do Informatyki")

courses = [
    Course(
        id="C_WDI_LEC",
        subject=subj_wdi,
        course_type='lecture',
        student_group=lecture_group,
        total_semester_hours=30, # 15 weeks * 2h
        potential_teachers=[teachers[0], teachers[1]],
        required_room_type='lecture'
    ),
    Course(
        id="C_WDI_LAB1",
        subject=subj_wdi,
        course_type='lab',
        student_group=lg1,
        total_semester_hours=30,
        potential_teachers=[teachers[0]],
        required_room_type='computer_lab'
    ),
    Course(
        id="C_WDI_LAB2",
        subject=subj_wdi,
        course_type='lab',
        student_group=lg2,
        total_semester_hours=30,
        potential_teachers=[teachers[0]],
        required_room_type='computer_lab'
    ),
]

# 6. Didactic Loads
# Total course hours for WDI: lecture=30, lab=60. Total=90.
# Total load hours: lecture=15+15=30, lab=60. Total=90. This should now match.
loads = [
    DidacticLoad(teacher=teachers[0], subject=subj_wdi, load={"lecture": 15, "lab": 60}),
    DidacticLoad(teacher=teachers[1], subject=subj_wdi, load={"lecture": 15})
]
