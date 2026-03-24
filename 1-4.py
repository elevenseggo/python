class Student:
    def __init__(self, name, surname, gender):
        self.name = name
        self.surname = surname
        self.gender = gender
        self.finished_courses = []
        self.courses_in_progress = []
        self.grades = {}

    def rate_lecture(self, lecturer, course, grade):
        if not isinstance(lecturer, Lecturer):
            return f'{lecturer.name} {lecturer.surname} не является лектором!'
        if grade < 1 or grade > 10:
            return f'Оценка {grade} не соответствует десятибалльной системе!'
        if course not in self.courses_in_progress:
            return f'Студент {self.name} {self.surname} не записан на курс {course}!'
        if course not in lecturer.courses_attached:
            return f'Лектор {lecturer.name} {lecturer.surname} не ведет курс {course}!'
        if course not in lecturer.grades:
            lecturer.grades[course] = []
        lecturer.grades[course].append(grade)

        return f'Студент {self.name} {self.surname} оценил курс {course} лектора {lecturer.name} {lecturer.surname} на {grade}!'

    def get_average_grade(self):
        if self.grades:
            all_grades = []
            for grades in self.grades.values():
                all_grades.extend(grades)
            return sum(all_grades) / len(all_grades)
        else:
            return 0

    def __str__(self):
        average = self.get_average_grade()
        return f'\nИмя: {self.name}\nфамилия: {self.surname}\nСредняя оценка за домашние задания: {average:.2f} \nКурсы в процессе изучения: {', '.join(self.courses_in_progress) if self.courses_in_progress else 'нет'}\nЗавершенные курсы: {', '.join(self.finished_courses) if self.finished_courses else 'нет'}'

    def __lt__(self, other):
        if not isinstance(other, Student):
            return NotImplemented
        return self.get_average_grade() < other.get_average_grade()

    def __le__(self, other):
        if not isinstance(other, Student):
            return NotImplemented
        return self.get_average_grade() <= other.get_average_grade()

    def __gt__(self, other):
        if not isinstance(other, Student):
            return NotImplemented
        return self.get_average_grade() > other.get_average_grade()

    def __ge__(self, other):
        if not isinstance(other, Student):
            return NotImplemented
        return self.get_average_grade() >= other.get_average_grade()

    def __eq__(self, other):
        if not isinstance(other, Student):
            return NotImplemented
        return self.get_average_grade() == other.get_average_grade()

    def __ne__(self, other):
        if not isinstance(other, Student):
            return NotImplemented
        return self.get_average_grade() != other.get_average_grade()

class Mentor:
    def __init__(self, name, surname):
        self.name = name
        self.surname = surname
        self.courses_attached = []

class Lecturer(Mentor):
    def __init__(self, name, surname):
        super().__init__(name, surname)
        self.grades = {}

    def get_average_grade(self):
        if self.grades:
            all_grades = []
            for grades in self.grades.values():
                all_grades.extend(grades)
            return sum(all_grades) / len(all_grades)
        else:
            return 0

    def __str__(self):
        average = self.get_average_grade()
        return f'\nИмя: {self.name}\nФамилия: {self.surname}\nСредняя оценка за лекции: {average:.2f}'

    def __lt__(self, other):
        if not isinstance(other, Lecturer):
            return NotImplemented
        return self.get_average_grade() < other.get_average_grade()

    def __le__(self, other):
        if not isinstance(other, Lecturer):
            return NotImplemented
        return self.get_average_grade() <= other.get_average_grade()

    def __gt__(self, other):
        if not isinstance(other, Lecturer):
            return NotImplemented
        return self.get_average_grade() > other.get_average_grade()

    def __ge__(self, other):
        if not isinstance(other, Lecturer):
            return NotImplemented
        return self.get_average_grade() >= other.get_average_grade()

    def __eq__(self, other):
        if not isinstance(other, Lecturer):
            return NotImplemented
        return self.get_average_grade() == other.get_average_grade()

    def __ne__(self, other):
        if not isinstance(other, Lecturer):
            return NotImplemented
        return self.get_average_grade() != other.get_average_grade()

class Reviewer(Mentor):
    def rate_hw(self, student, course, grade):
        if isinstance(student, Student) and course in self.courses_attached and course in student.courses_in_progress:
            if course in student.grades:
                student.grades[course] += [grade]
            else:
                student.grades[course] = [grade]
        else:
            return 'Ошибка'

    def __str__(self):
        return f'\nИмя: {self.name}\nФамилия: {self.surname}'

#ЛЕКТОРЫ
lecturer1 = Lecturer('Иван', 'Иванов')
lecturer1.courses_attached += ['Python', 'C++']

lecturer2 = Lecturer('Сидор', 'Сидоров')
lecturer2.courses_attached += ['C#', 'JavaScript']

#ПРОВЕРЯЮЩИЕ
reviewer1 = Reviewer('Пётр', 'Петров')
reviewer1.courses_attached += ['Python', 'C++']

reviewer2 = Reviewer('Егор', 'Егоров')
reviewer2.courses_attached += ['C#', 'JavaScript']

#СТУДЕНТЫ
student1 = Student('Ольга', 'Алёхина', 'Ж')
student1.courses_in_progress += ['Python', 'Java']
student1.grades = {'Python': [10, 10, 10], 'Java': [9, 10, 9]}

student2 = Student('Ирина', 'Сухожилова', 'Ж')
student2.courses_in_progress += ['JavaScript', 'C#']
student2.grades = {'JavaScript': [6, 7, 9], 'C#': [6, 6, 10]}

#ПРОВЕРКИ ЗАДАНИЯ 1-4

print(isinstance(lecturer1, Mentor)) # True
print(isinstance(reviewer1, Mentor)) # True
print(lecturer1.courses_attached)    # []
print(reviewer1.courses_attached)    # []

print(student1.rate_lecture(lecturer1, 'Python', 7))
print(student1.rate_lecture(lecturer2, 'JavaScript', 10))# None
print(student1.rate_lecture(lecturer1, 'Java', 8))     # Ошибка
print(student1.rate_lecture(lecturer1, 'С++', 8))      # Ошибка
print(student1.rate_lecture(reviewer1, 'Python', 6))   # Ошибка

print(lecturer1.grades)  # {'Python': [7]}

#вывод по 2 экземпляра каждого класса

print('\nСтуденты:')
print(student1)
print(student2)

print('\nПроверяющие:')
print(reviewer1)
print(reviewer2)

print('\nЛекторы:')
print(lecturer1)
print(lecturer2)

#сравнения оценок

print(f'\nСредняя оценка {lecturer1.name} {lecturer1.surname}: {lecturer1.get_average_grade():.2f}')
print(f'Средняя оценка {lecturer2.name} {lecturer2.surname}: {lecturer2.get_average_grade():.2f}')
print(f'{lecturer1.name} > {lecturer2.name}: {lecturer1 > lecturer2}')
print(f'{lecturer1.name} < {lecturer2.name}: {lecturer1 < lecturer2}')
print(f'{lecturer1.name} = {lecturer2.name}: {lecturer1 == lecturer2}')

print(f'\nСредняя оценка {student1.name} {student1.surname}: {student1.get_average_grade():.2f}')
print(f'Средняя оценка {student2.name} {student2.surname}: {student2.get_average_grade():.2f}')
print(f'{student1.name} > {student2.name}: {student1 > student2}')
print(f'{student1.name} < {student2.name}: {student1 < student2}')
print(f'{student1.name} = {student2.name}: {student1 == student2}')

def average_student_grade_for_course(students_list, course_name):

    all_grades = []
    for student in students_list:
        if course_name in student.grades:
            all_grades.extend(student.grades[course_name])

    if not all_grades:
        return 0
    return sum(all_grades) / len(all_grades)


def average_lecturer_grade_for_course(lecturers_list, course_name):

    all_grades = []
    for lecturer in lecturers_list:
        if course_name in lecturer.grades:
            all_grades.extend(lecturer.grades[course_name])

    if not all_grades:
        return 0
    return sum(all_grades) / len(all_grades)

lecturer1.grades = {'Python': [10, 9, 8], 'C++': [9, 10]}
lecturer2.grades = {'C#': [7, 8, 6], 'JavaScript': [8, 7]}

print(f"\nСредняя оценка за курс 'Python' у всех студентов: {average_student_grade_for_course([student1, student2], 'Python'):.2f}")
print(f"Средняя оценка за курс 'Java' у всех студентов: {average_student_grade_for_course([student1, student2], 'Java'):.2f}")
print(f"Средняя оценка за курс 'JavaScript' у всех студентов: {average_student_grade_for_course([student1, student2], 'JavaScript'):.2f}")

print(f"\nСредняя оценка за курс 'Python' у всех лекторов: {average_lecturer_grade_for_course([lecturer1, lecturer2], 'Python'):.2f}")
print(f"Средняя оценка за курс 'C#' у всех лекторов: {average_lecturer_grade_for_course([lecturer1, lecturer2], 'C#'):.2f}")
print(f"Средняя оценка за курс 'JavaScript' у всех лекторов: {average_lecturer_grade_for_course([lecturer1, lecturer2], 'JavaScript'):.2f}")