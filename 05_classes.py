# Classes and objects (OOP)

class Student:
    school = "AASTU"  # class attribute

    def __init__(self, name, grades=None):
        self.name = name
        self.grades = grades or []

    def add_grade(self, grade):
        self.grades.append(grade)

    def average(self):
        if not self.grades:
            return 0
        return sum(self.grades) / len(self.grades)

    def __str__(self):
        return f"{self.name} (average: {self.average():.1f})"


class GraduateStudent(Student):  # inheritance
    def __init__(self, name, thesis):
        super().__init__(name)
        self.thesis = thesis

    def __str__(self):
        return f"{super().__str__()} - thesis: {self.thesis}"


s1 = Student("Abel")
s1.add_grade(85)
s1.add_grade(92)
print(s1)

g1 = GraduateStudent("Hana", "Machine Learning in Agriculture")
g1.add_grade(95)
print(g1)