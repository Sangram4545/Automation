students = [
    {"name": "Alice", "grade": "A"},
    {"name": "Bob", "grade": "B"},
    {"name": "Charlie", "grade": "A"},
    {"name": "David", "grade": "C"},
]

group_by_grades = {}

for student in students:
    grade = student['grade']
    if grade not in group_by_grades:
        group_by_grades[grade] = []

    group_by_grades[grade].append(student['name'])
print(group_by_grades)











# grouped_by_grade = {}
#
# for student in students:
#     grade = student["grade"]
#     name = student["name"]
#     if grade not in grouped_by_grade:
#         grouped_by_grade[grade] = []
#
#     grouped_by_grade[grade].append(name)
#
# print(grouped_by_grade)


grouped_by_grade2= {}
for student in students:
    if student['grade'] not in grouped_by_grade2:
        grouped_by_grade2[student['grade']] = []

    grouped_by_grade2[student['grade']].append(student['name'])

print(grouped_by_grade2)
