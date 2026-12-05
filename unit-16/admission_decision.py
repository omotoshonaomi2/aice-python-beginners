age = int(input("Enter your age: "))
gpa = float(input("Enter your GPA: "))
has_laptop = input("Do you own a laptop? (yes/no): ").lower()

if gpa >= 3.5 and age <= 25 and has_laptop == "yes":
    decision = "Admitted"
elif gpa >= 3.0 and age <= 25:
    decision = "Provisionally admitted"
else:
    decsion = "Not Admitted"

message = "Congratulations!" if decision == "Admitted" else "Thank you for applying."

print("Admission decision:", decision)
print(message)

