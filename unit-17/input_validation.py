score = int(input("Enter your score (0-100): "))

while score < 0 or score > 100:
    print("Invalid score. please try again.")
    score = int(input("Enter your score (0-100): "))

print("Valid score recieved:", score)


