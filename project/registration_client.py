import sqlite3
import pickle
import datetime

from registration_database import RegistrationDatabase
from data_loader import DataLoader
from enrollments import Enrollment

DATABASE_NAME = 'registration.db'
STUDENTS_FILE = 'project/data/students.dat'
COURSES_FILE = 'project/data/courses.dat'

# Menu choices
LOAD_STUDENTS = 1
LOAD_COURSES = 2
ENROLL_STUDENT = 3
VIEW_STUDENTS = 4
VIEW_COURSES = 5
VIEW_ENROLLMENTS = 6
VIEW_STUDENTS_IN_COURSE = 7
VIEW_COURSES_FOR_STUDENT = 8
EXIT = 9


def main():
    # Create the RegistrationDatabase and DataLoader objects
    try:
        db = RegistrationDatabase(DATABASE_NAME)
    except sqlite3.Error as err:
        print(f'Error: could not open the database {DATABASE_NAME}: {err}')
        return
    loader = DataLoader(db)

    # Load courses and students data from files to the tables
    load_courses(loader, db)
    load_students(loader, db)

    # Create a menu loop to allow the user various kinds of operation until exits.
    choice = 0
    try:
        while choice != EXIT:
            display_menu()
            choice = read_int('Enter your choice: ')

            # Any database error inside one action is reported, rolled
            # back, and the menu keeps running.
            try:
                if choice == LOAD_STUDENTS:
                    load_students(loader, db)
                elif choice == LOAD_COURSES:
                    load_courses(loader, db)
                elif choice == ENROLL_STUDENT:
                    enroll_student(db)
                elif choice == VIEW_STUDENTS:
                    view_all_students(db)
                elif choice == VIEW_COURSES:
                    view_all_courses(db)
                elif choice == VIEW_ENROLLMENTS:
                    view_all_enrollments(db)
                elif choice == VIEW_STUDENTS_IN_COURSE:
                    view_students_in_course(db)
                elif choice == VIEW_COURSES_FOR_STUDENT:
                    view_courses_for_student(db)
                elif choice == EXIT:
                    print('Goodbye!')
                elif choice is not None:
                    print(f'Please enter a number from {LOAD_STUDENTS} '
                          f'to {EXIT}.')
            except sqlite3.Error as err:
                db.rollback()
                print(f'Database error: {err}')
                print('No changes were saved. Please try again.')
    except (KeyboardInterrupt, EOFError):
        # The user pressed Ctrl+C or input ended. Undo anything unsaved.
        db.rollback()
        print()
        print('Program stopped. Any unsaved changes were rolled back.')
    finally:
        # Always close the database, however the program ends.
        db.close()


def display_menu():
    # Print the numbered menu of available actions.
    print()
    print('====== College Registration System ======')
    print('1. Load students from file')
    print('2. Load courses from file')
    print('3. Enroll a student in a course')
    print('4. View all students')
    print('5. View all courses')
    print('6. View all enrollments')
    print('7. View students in a course')
    print('8. View courses for a student')
    print('9. Exit')


def read_int(prompt):
    # A utility function shared by all worker function for interger reading and validation.
    # Prompt the user for input and return it as an int, or None if invalid.
    text = input(prompt).strip()
    if text == '':
        print('Error: nothing was entered.')
        return None
    try:
        return int(text)
    except ValueError:
        print(f'Error: "{text}" is not a whole number.')
        return None


def load_students(loader, db):
    # Load STUDENTS_FILE through loader. Print how many records were added
    # and updated. Use try/except statement to catch various error and roll back transaction in error.
    try:
        inserted, updated = loader.load_students(STUDENTS_FILE)
        print(f'Students loaded: {inserted} added, {updated} updated.')
    except FileNotFoundError:
        db.rollback()
        print(f'Error: the file {STUDENTS_FILE} was not found.')
        print('No students were loaded.')
    except OSError as err:
        db.rollback()
        print(f'Error: could not read {STUDENTS_FILE}: {err}')
        print('No students were loaded.')
    except (pickle.UnpicklingError, EOFError):
        db.rollback()
        print(f'Error: {STUDENTS_FILE} is empty or not a valid data file.')
        print('No students were loaded.')
    except ValueError as err:
        db.rollback()
        print(f'Error in {STUDENTS_FILE}: {err}')
        print('No students were loaded.')
    except sqlite3.Error as err:
        db.rollback()
        print(f'Database error while loading students: {err}')
        print('No students were loaded.')
    except Exception as err:
        db.rollback()
        print(f'Unexpected error while loading students: {err}')
        print('No students were loaded.')


def load_courses(loader, db):
    # Similar to load_students(loader, db)
    try:
        inserted, updated = loader.load_courses(COURSES_FILE)
        print(f'Courses loaded: {inserted} added, {updated} updated.')
    except FileNotFoundError:
        db.rollback()
        print(f'Error: the file {COURSES_FILE} was not found.')
        print('No courses were loaded.')
    except OSError as err:
        db.rollback()
        print(f'Error: could not read {COURSES_FILE}: {err}')
        print('No courses were loaded.')
    except (pickle.UnpicklingError, EOFError):
        db.rollback()
        print(f'Error: {COURSES_FILE} is empty or not a valid data file.')
        print('No courses were loaded.')
    except ValueError as err:
        db.rollback()
        print(f'Error in {COURSES_FILE}: {err}')
        print('No courses were loaded.')
    except sqlite3.Error as err:
        db.rollback()
        print(f'Database error while loading courses: {err}')
        print('No courses were loaded.')
    except Exception as err:
        db.rollback()
        print(f'Unexpected error while loading courses: {err}')
        print('No courses were loaded.')


def enroll_student(db):
    # Show the current students and courses.
    if len(db.get_all_students()) == 0 or len(db.get_all_courses()) == 0:
        print('Error: there must be at least one student and one course '
              'before you can enroll. Load them from the menu first.')
        return
    view_all_students(db)
    view_all_courses(db)

    # Read a StudentID and CourseID from the user and verify both exist.
    student_id = read_int('Enter the Student ID: ')
    if student_id is None:
        return
    if not db.student_exists(student_id):
        print(f'Error: there is no student with ID {student_id}.')
        return

    course_id = read_int('Enter the Course ID: ')
    if course_id is None:
        return
    if not db.course_exists(course_id):
        print(f'Error: there is no course with ID {course_id}.')
        return

    # Add the enrollment and print status message of transaction.
    enroll_date = datetime.date.today().isoformat()
    enrollment = Enrollment(student_id, course_id, enroll_date)
    try:
        db.add_enrollment(enrollment)
        print(f'Enrollment saved on {enroll_date}.')
    except sqlite3.IntegrityError as err:
        db.rollback()
        if 'UNIQUE' in str(err):
            print('Error: that student is already enrolled in that course.')
        else:
            print(f'Error: enrollment not saved: {err}')
    except sqlite3.Error as err:
        db.rollback()
        print(f'Database error, enrollment not saved: {err}')


def view_all_students(db):
    # Print every student in the database.
    students = db.get_all_students()
    print()
    print('--- Students ---')
    if len(students) == 0:
        print('There are no students.')
    else:
        print(f'{"ID":<5}{"Name":<20}Major')
        for student in students:
            print(student)


def view_all_courses(db):
    # Print every course in the database.
    courses = db.get_all_courses()
    print()
    print('--- Courses ---')
    if len(courses) == 0:
        print('There are no courses.')
    else:
        print(f'{"ID":<5}{"Title":<46}{"Department":<25}Credits')
        for course in courses:
            print(course)


def view_all_enrollments(db):
    # Print every enrollment as "Student: ...   Course: ...".
    enrollments = db.get_all_enrollments()
    print()
    print('--- Enrollments ---')
    if len(enrollments) == 0:
        print('There are no enrollments.')
    else:
        for name, title in enrollments:
            print(f'Student: {name:<20}Course: {title}')


def view_students_in_course(db):
    # Show the courses
    if len(db.get_all_courses()) == 0:
        print('There are no courses yet. Load them from the menu first.')
        return
    view_all_courses(db)

    # Read a CourseID from the user
    course_id = read_int('Enter the Course ID: ')
    if course_id is None:
        return

    # Print every student enrolled in that course.
    title, names = db.get_students_in_course(course_id)
    if title is None:
        print(f'Error: there is no course with ID {course_id}.')
    elif len(names) == 0:
        print(f'No students are enrolled in {title}.')
    else:
        print(f'Students enrolled in {title}:')
        for name in names:
            print(f'  {name}')


def view_courses_for_student(db):
    # Show the students
    if len(db.get_all_students()) == 0:
        print('There are no students yet. Load them from the menu first.')
        return
    view_all_students(db)

    # Read a StudentID from the user
    student_id = read_int('Enter the Student ID: ')
    if student_id is None:
        return

    # Print every course that the student is enrolled in.
    name, titles = db.get_courses_for_student(student_id)
    if name is None:
        print(f'Error: there is no student with ID {student_id}.')
    elif len(titles) == 0:
        print(f'{name} is not enrolled in any courses.')
    else:
        print(f'Courses for {name}:')
        for title in titles:
            print(f'  {title}')


# Execute the main function.
if __name__ == '__main__':
    main()
