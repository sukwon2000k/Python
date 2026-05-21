# class Student:
#     def __init__(self,name, score):
#         self.name=name
#         self.score=score

# class StudentList:
#     def __init__(self):
#         self.students=[]
        

#     def append(self, student):
#         self.students.append(student)

#     def get_average(self):
#         sum(students.score)/len(students)

#     def get_first_by_score(self):
#         max(students.score)

#     def get_last_by_score(self):
#         min(students.score)


# students = StudentList()
# students.append(Student("구름", 100))
# students.append(Student("별", 49))
# students.append(Student("초코", 81))
# students.append(Student("아지", 90))

# print(f"학급의 평균 점수는 {students.get_average()}입니다.")
# print(f"가장 성적이 높은 학생은 {students.get_first_by_score().name}입니다")
# print(f"가장 성적이 낮은 학생은 {students.get_last_by_score().name}입니다")


class Student:
    def __init__(self, name, score):
        self.name = name
        self.score = score


class StudentList:
    def __init__(self):
        self.students = []

    def append(self, student):
        self.students.append(student)

    def get_average(self):
        total = 0

        for student in self.students:
            total += student.score

        return total / len(self.students)

    def get_first_by_score(self):
        return max(
            self.students,
            key=lambda student: student.score
        )

    def get_last_by_score(self):
        return min(
            self.students,
            key=lambda student: student.score
        )


students = StudentList()

students.append(Student("구름", 100))
students.append(Student("별", 49))
students.append(Student("초코", 81))
students.append(Student("아지", 90))

print(f"학급의 평균 점수는 {students.get_average()}입니다.")
print(f"가장 성적이 높은 학생은 {students.get_first_by_score().name}입니다")
print(f"가장 성적이 낮은 학생은 {students.get_last_by_score().name}입니다")

# return sum([
#     student.score
#     for student in self.students
# ]) / len(self.students)