students = [
        {"name": "Naomi", "score": 85},
        {"name": "David", "score": 78},
        {"name": "Sarah", "score": 92},
        {"name": "John", "score": 74},
        {"name": "Grace", "score": 88},
]

total = 0

for student in students:
    total += student["score"]

average = total / len(students)

sorted_students = sorted(students, key=lambda student: student["name"])

print("Total score:", total)
print("Average score:", average)

print("Students sorted by name:")

for student in sorted_students:
    print(student["name"])

