# The Course class holds the data for one row of the Courses table.


class Course:

    def __init__(self, course_id, title, department, credits):
        self.__course_id = course_id
        self.__title = title
        self.__department = department
        self.__credits = credits

    # Mutators

    def set_course_id(self, course_id):
        self.__course_id = course_id

    def set_title(self, title):
        self.__title = title

    def set_department(self, department):
        self.__department = department

    def set_credits(self, credits):
        self.__credits = credits

    # Accessors

    def get_course_id(self):
        return self.__course_id

    def get_title(self):
        return self.__title

    def get_department(self):
        return self.__department

    def get_credits(self):
        return self.__credits

    def __str__(self):
        return (f'{self.__course_id:<5}{self.__title:<46}'
                f'{self.__department:<25}{self.__credits}')
