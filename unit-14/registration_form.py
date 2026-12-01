name = input("Enter your full name: ")
country = input("Enter your country: ")
age = input("Enter your age: ")
gpa = input("Enter your GPA: ")


name = name.strip().title()
country = country.strip().title()

age = int(age)
gpa = float(gpa)

print("\n===== REGISTRATION SUMMARY =====")
print(f"Name: {name}")
print(f"Country: {country}")
print(f"Age: {age}")
print(f"GPA: {gpa:.2f}")
print("======================================")

