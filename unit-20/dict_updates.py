student = {
        "name": "Naomi",
        "age": 20,
        "course": "History"
}

student["level"] = 400
student["state"] = "Osun"

student["age"] = 21

student.pop("state")

if "course" in student:
    print("course:", student["course"])
else:
    print("Course not found")

print(student)

