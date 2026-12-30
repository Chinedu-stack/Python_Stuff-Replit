# numbers = [4, 7, 10, 13, 16, 19, 22, 25]

# large_numbers = [number * 2 for number in numbers if number >= 13]
# print(large_numbers)

# numbers = [1, 2, 3, 4, 5]

# squares = {number:number ** 2 for number in numbers}
# print(squares)

# students = {
#     "James": 75,
#     "Daniel": 82,
#     "Sarah": 91,
#     "Michael": 64
# }

# passed_students = {student: score for student, score in students.items() if score >= 70}
# print(passed_students)

students = {
    "James": 75,
    "Daniel": 82,
    "Sarah": 91,
    "Michael": 64
}

student_grades = {
    student: "A" if score >= 90
    else "B" if score >= 80
    else "C" if score >=70
    else "D"
    for student, score in students.items()
}

print(student_grades)