class Student:
    """
    Class has basic information about a student: ID, Name
    Operations: order by id, string representation (repr)
    """
    def __init__(self, student_id, student_name):
        self.id = student_id
        self.name = student_name

    def __lt__(self, other):
        return self.id < other.id #descending

    def __repr__(self):
        return  f"{self.id}-{self.name}"

class Teacher:
    """
    Class has basic information about a teacher: ID, Name
    Operations: order by id, string representation (repr)
    """
    def __init__(self, teacher_id, teacher_name):
        self.id = teacher_id
        self.name = teacher_name

    def __lt__(self, other):
        return self.id < other.id

    def __repr__(self):
        return f"{self.id}-{self.name}"
