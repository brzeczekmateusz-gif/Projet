import argparse
from generator_planu.data.sample_data import (
    courses, rooms, teachers, calendar, loads
)
from generator_planu.logic.validator import Validator, ValidationError
from generator_planu.logic.scheduler import Scheduler

def run_scheduler():
    """
    The main function to run the validation and scheduling process.
    """
    print("Loading data...")
    # In a real app, this data would be loaded from a database or config files.

    # 1. Validate data
    print("Validating data consistency...")
    try:
        validator = Validator(courses=courses, loads=loads, rooms=rooms)
        validator.run_all_checks()
    except ValidationError as e:
        print("\\n--- VALIDATION FAILED ---")
        print(e)
        return

    # 2. Run scheduler
    print("\\n--- SCHEDULING ---")
    scheduler = Scheduler(courses=courses, rooms=rooms, teachers=teachers, calendar=calendar)
    schedule = scheduler.solve()

    # 3. Print results
    if schedule:
        print("\\n--- SCHEDULE FOUND ---")
        for event in schedule:
            print(f"- {event.course.subject.name} ({event.course.course_type}) "
                  f"for {event.course.student_group.name}: "
                  f"{event.time_slot} with {event.teacher.name} in {event.room.name}")
    else:
        print("\\n--- NO SCHEDULE FOUND ---")


def main():
    """
    The main CLI entry point.
    """
    parser = argparse.ArgumentParser(description="A backtracking-based class scheduling program.")
    parser.add_argument(
        'command',
        choices=['generate'],
        help="The command to execute. 'generate' will attempt to create a schedule."
    )

    args = parser.parse_args()

    if args.command == 'generate':
        run_scheduler()

if __name__ == '__main__':
    main()
