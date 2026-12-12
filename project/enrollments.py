# The Enrollment class holds the data for one row of the Enrollments table.
# EnrollmentID is not stored here because SQLite assigns it automatically
# when the row is inserted.


class Enrollment:

    def __init__(self, student_id, course_id, enroll_date):
        self.__student_id = student_id
        self.__course_id = course_id
        self.__enroll_date = enroll_date

    # Mutators

    def set_student_id(self, student_id):
        self.__student_id = student_id

    def set_course_id(self, course_id):
        self.__course_id = course_id

    def set_enroll_date(self, enroll_date):
        self.__enroll_date = enroll_date

    # Accessors

    def get_student_id(self):
        return self.__student_id

    def get_course_id(self):
        return self.__course_id

    def get_enroll_date(self):
        return self.__enroll_date

    def __str__(self):
        return (f'Student ID: {self.__student_id}  Course ID: '
                f'{self.__course_id}  Date: {self.__enroll_date}')
