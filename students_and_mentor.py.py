class Mentor:
    """
    Базовый класс.
    """

    def __init__(self, name, surname):
        """
        Инициализирует экземпляр Mentor.
        """
        self.name = name
        self.surname = surname
        self.courses_attached = []

    def __str__(self):
        """
        Возвращает строковое представление объекта.
        """
        return f'Имя: {self.name}\nФамилия: {self.surname}'


class Lecturer(Mentor):
    """
    Класс, представляющий лектора.

    Наследует от Mentor. Добавляет возможность оценивать лекции.
    """

    def __init__(self, name, surname):
        """
        Инициализирует экземпляр Lecturer.
        """
        super().__init__(name, surname)
        self.grades = {}

    def avg_lecture_score(self):
        """
        Вычисляет среднюю оценку за лекции по всем прикреплённым курсам.

        Если оценок нет, возвращает 0.
        """
        if not self.grades:
            return 0
        total_grader = sum([sum(grades) for grades in self.grades.values()])
        total_count = sum([len(grades) for grades in self.grades.values()])
        return round(total_grader / total_count, 1)

    def __str__(self):
        """
        Возвращает строковое представление лектора.

        Включает имя, фамилию и среднюю оценку за лекции.
        """
        return (f'{super().__str__()}\n'
                f'Средняя оценка за лекцию: {self.avg_lecture_score()}')

    def __lt__(self, other):
        """
        Сравнивает среднюю оценку текущего лектора с оценкой другого лектора.
        """
        if isinstance(other, Lecturer):
            return self.avg_lecture_score() < other.avg_lecture_score()
        return NotImplemented

    def __eq__(self, other):
        """
        Сравнивает средние оценки двух лекторов.
        """
        if isinstance(other, Lecturer):
            return self.avg_lecture_score() == other.avg_lecture_score()
        return NotImplemented


class Reviewer(Mentor):
    """
    Класс, представляющий эксперта (проверяющего домашние задания).

    Наследует от Mentor. Позволяет выставлять оценки студентам.
    """

    def __init__(self, name, surname):
        """
        Инициализирует экземпляр Reviewer.
        """
        super().__init__(name, surname)

    def rate_hw(self, student, course, grade):
        """
        Выставляет оценку студенту за домашнее задание по курсу.

        Оценка выставляется только если:
        - student является экземпляром Student;
        - course есть в списке прикреплённых у эксперта;
        - course есть в списке текущих курсов студента.
        """
        if isinstance(student, Student) \
                and course in self.courses_attached \
                and course in student.courses_in_progress:
            if course in student.grades:
                student.grades[course] += [grade]
            else:
                student.grades[course] = [grade]
        else:
            return 'Ошибка'


class Student(Mentor):
    """
    Класс, представляющий студента.

    Наследует от Mentor. Позволяет:
    - хранить информацию о текущих и завершённых курсах;
    - выставлять оценки лекторам;
    - вычислять средний балл по домашним заданиям.
    """

    def __init__(self, name, surname, gender):
        """
        Инициализирует экземпляр Student.
        """
        super().__init__(name, surname)
        self.gender = gender
        self.finished_courses = []
        self.courses_in_progress = []
        self.grades = {}

    def rate_lecture(self, lecturer, course, grade):
        """
        Выставляет оценку лектору за лекцию по курсу.

        Оценка выставляется только если:
        - lecturer является экземпляром Lecturer;
        - course есть в списке прикреплённых у лектора;
        - course есть в списке текущих курсов студента.
        """
        if isinstance(lecturer, Lecturer) and \
                course in lecturer.courses_attached and \
                course in self.courses_in_progress:
            if course in lecturer.grades:
                lecturer.grades[course] += [grade]
            else:
                lecturer.grades[course] = [grade]
        else:
            return 'Ошибка'

    def average_score(self):
        """
        Вычисляет средний балл по всем домашним заданиям студента.

        Если оценок нет, возвращает 0.
        """
        if not self.grades:
            return 0
        total_grader = sum([sum(grades) for grades in self.grades.values()])
        total_count = sum([len(grades) for grades in self.grades.values()])
        return round(total_grader / total_count, 1)

    def __str__(self):
        """
        Возвращает строковое представление студента.
        """
        avg_grades = self.average_score()
        finished_courses = ', '.join(self.finished_courses)
        courses_in_progress = ', '.join(self.courses_in_progress)
        return (f'{super().__str__()}\n'
                f'Пол: {self.gender}\n'
                f'Средняя оценка за домашние задания: {avg_grades}\n'
                f'Курсы в процессе изучения: {courses_in_progress}\n'
                f'Завершенные курсы: {finished_courses}')

    def __lt__(self, other):
        """
        Сравнивает среднюю оценку текущего студента с оценкой другого студента.
        """
        if isinstance(other, Student):
            return self.average_score() < other.average_score()
        return NotImplemented

    def __eq__(self, other):
        """
        Сравнивает средние оценки двух студентов.
        """
        if isinstance(other, Student):
            return self.average_score() == other.average_score()
        return NotImplemented


def average_score_student(students, course):
    """
    Вычисляет среднюю оценку по конкретному курсу среди списка студентов.
    """
    total_grades = []
    for student in students:
        if course in student.grades:
            total_grades.extend(student.grades[course])
    if total_grades:
        return round(sum(total_grades) / len(total_grades), 1)
    return 0


def average_score_lecturer(lecturers, course):
    """
    Вычисляет среднюю оценку по конкретному курсу среди списка лекторов.
    """
    total_grades = []
    for lecturer in lecturers:
        if course in lecturer.grades:
            total_grades.extend(lecturer.grades[course])
    if total_grades:
        return round(sum(total_grades) / len(total_grades), 1)
    return 0


lecturer = Lecturer('Иван', 'Иванов')
reviewer = Reviewer('Пётр', 'Петров')
student = Student('Алёхина', 'Ольга', 'Ж')

# Вывод к заданию №1
print('-' * 10, 'Задание №1', '-' * 10)
print(isinstance(lecturer, Mentor))  # True
print(isinstance(reviewer, Mentor))  # True
print(lecturer.courses_attached)    # []
print(reviewer.courses_attached)    # []

# Вывод к заданию №2
print('-' * 10, 'Задание №2', '-' * 10)
student.courses_in_progress += ['Python', 'Java']
lecturer.courses_attached += ['Python', 'C++']
reviewer.courses_attached += ['Python', 'C++']

print(student.rate_lecture(lecturer, 'Python', 7))   # None
print(student.rate_lecture(lecturer, 'Java', 8))     # Ошибка
print(student.rate_lecture(lecturer, 'C++', 8))      # Ошибка
print(student.rate_lecture(reviewer, 'Python', 6))   # Ошибка

print(lecturer.grades)  # {'Python': [7]}

# Вывод к заданию №3
print('-' * 10, 'Задание №3', '-' * 10)
print(f'Эксперт\n{reviewer}\n')
print(f'Лектор\n{lecturer}\n')
print(f'Студент\n{student}\n')

# Вывод к заданию №4
print('-' * 10, 'Задание №4', '-' * 10)
# Создание экземпляров
lecturer1 = Lecturer('Иван', 'Иванов')
lecturer2 = Lecturer('Анна', 'Петрова')
reviewer1 = Reviewer('Пётр', 'Петров')
reviewer2 = Reviewer('Мария', 'Сидорова')
student1 = Student('Алёхина', 'Ольга', 'Ж')
student2 = Student('Иванов', 'Иван', 'М')

# Настройка курсов
student1.courses_in_progress += ['Python', 'Java']
student2.courses_in_progress += ['Python', 'C++']
student1.finished_courses += ['Введение в программирование']
student2.finished_courses += ['Введение в программирование']
lecturer1.courses_attached += ['Python']
lecturer2.courses_attached += ['Java']
reviewer1.courses_attached += ['Python']
reviewer2.courses_attached += ['Java']

# Выставление оценок
reviewer1.rate_hw(student1, 'Python', 8)
reviewer1.rate_hw(student2, 'Java', 9)
student1.rate_lecture(lecturer1, 'Python', 7)
student2.rate_lecture(lecturer2, 'Java', 10)

# Вывод информации
print('-' * 10, 'Вывод инфо', '-' * 10)
print(f'Лектор\n{lecturer1}\n')
print(f'Лектор\n{lecturer2}\n')
print(f'Студент\n{student1}\n')
print(f'Студент\n{student2}\n')

# Сравнение
print('-' * 10, 'Сравнение', '-' * 10)
print(lecturer1 == lecturer2)
print(student1 < student2)

# Средние оценки по курсу
print('-' * 10, 'Средние оценки', '-' * 10)
print(average_score_student([student1, student2], 'Python'))
print(average_score_lecturer([lecturer1], 'Python'))
