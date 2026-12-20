students = {
    "James": 78,
    "Sarah": 92,
    "David": 65,
    "Emily": 84,
    "Michael": 56
}

total_score = 0

highest_score = list(students.values())[0]
highest_name = list(students.keys())[0]

lowest_score = list(students.values())[0]
lowest_name = list(students.keys())[0]

above_70 = []

for student, score in students.items():
    total_score += score
    if score >= 70:
        above_70.append(score)
    if score > highest_score:
        highest_score = score
        highest_name = student
    if score < lowest_score:
        lowest_score = score
        lowest_name = student


average = round((total_score/len(students)), 3)

print(f"Class Average: {average}")
print(f"Highest Score: {highest_name} ({highest_score})")
print(f"Lowest Score: {lowest_name} ({lowest_score})")
print(f"Students scoring 70+: {len(above_70)}")