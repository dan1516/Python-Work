# The Student class holds the data for one row of the Students table.


class Student:

    def __init__(self, student_id, name, major):
        self.__student_id = student_id
        self.__name = name
        self.__major = major

    # Mutators

    def set_student_id(self, student_id):
        self.__student_id = student_id

    def set_name(self, name):
        self.__name = name

    def set_major(self, major):
        self.__major = major

    # Accessors

    def get_student_id(self):
        return self.__student_id

    def get_name(self):
        return self.__name

    def get_major(self):
        return self.__major

    def __str__(self):
        return f'{self.__student_id:<5}{self.__name:<20}{self.__major}'
