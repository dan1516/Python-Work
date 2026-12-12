import pickle

from students import Student
from courses import Course


class DataLoader:
    """Reads student and course data from pickled .dat files and loads data into
    the database. Existing rows should be updated and new rows inserted.
    Each file load is committed as a single transaction.
    """

    def __init__(self, db):
        self.__db = db

    def load_students(self, file_path):
        # Unpickle the list of (StudentID, Name, Major) tuples from file_path.
        # Commit once when file is successfully loaded.
        # Return (inserted_count, updated_count).
        records = self.__read_records(file_path)

        # Check every record first, so a bad record stops the load before
        # anything is written to the database.
        for index in range(len(records)):
            self.__check_student(records[index], index + 1)

        inserted_count = 0
        updated_count = 0
        for record in records:
            student = Student(record[0], record[1].strip(), record[2].strip())
            if self.__db.student_exists(student.get_student_id()):
                self.__db.update_student(student)
                updated_count += 1
            else:
                self.__db.add_student(student)
                inserted_count += 1

        # Every row above is one transaction, so commit once at the end.
        # If anything raised an exception, we never get here and the
        # caller rolls the whole file back.
        self.__db.commit()
        return (inserted_count, updated_count)

    def load_courses(self, file_path):
        # Unpickle the list of (CourseID, Title, Department, Credits) tuples
        # from file_path. Commit once after the entire file has been processed. 
        # Return(inserted_count, updated_count).
        records = self.__read_records(file_path)

        for index in range(len(records)):
            self.__check_course(records[index], index + 1)

        inserted_count = 0
        updated_count = 0
        for record in records:
            course = Course(record[0], record[1].strip(), record[2].strip(),
                            record[3])
            if self.__db.course_exists(course.get_course_id()):
                self.__db.update_course(course)
                updated_count += 1
            else:
                self.__db.add_course(course)
                inserted_count += 1

        self.__db.commit()
        return (inserted_count, updated_count)

    # ---------------- Helper methods ----------------

    def __read_records(self, file_path):
        # Unpickle the file and make sure it holds a list of records.
        # The finally clause closes the file even if pickle.load fails.
        input_file = open(file_path, 'rb')
        try:
            records = pickle.load(input_file)
        finally:
            input_file.close()

        if not isinstance(records, list):
            raise ValueError('the file does not contain a list of records')
        if len(records) == 0:
            raise ValueError('the file contains no records')
        return records

    def __check_student(self, record, number):
        # Raise ValueError if the record is not (StudentID, Name, Major).
        if not isinstance(record, (tuple, list)) or len(record) != 3:
            raise ValueError(f'record {number} should have 3 fields '
                             '(StudentID, Name, Major)')
        self.__check_id(record[0], number, 'StudentID')
        self.__check_text(record[1], number, 'Name')
        self.__check_text(record[2], number, 'Major')

    def __check_course(self, record, number):
        # Raise ValueError if the record is not
        # (CourseID, Title, Department, Credits).
        if not isinstance(record, (tuple, list)) or len(record) != 4:
            raise ValueError(f'record {number} should have 4 fields '
                             '(CourseID, Title, Department, Credits)')
        self.__check_id(record[0], number, 'CourseID')
        self.__check_text(record[1], number, 'Title')
        self.__check_text(record[2], number, 'Department')
        credits = record[3]
        if (not isinstance(credits, int) or isinstance(credits, bool)
                or credits < 0):
            raise ValueError(f'record {number} has invalid Credits: '
                             f'{credits!r}')

    def __check_id(self, value, number, field):
        # An ID must be a whole number greater than 0.
        if not isinstance(value, int) or isinstance(value, bool) or value < 1:
            raise ValueError(f'record {number} has invalid {field}: {value!r}')

    def __check_text(self, value, number, field):
        # A text field must be a string that is not blank.
        if not isinstance(value, str) or value.strip() == '':
            raise ValueError(f'record {number} has a blank or invalid '
                             f'{field}: {value!r}')
