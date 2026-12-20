name = input("Name: ")
scores = []

again = True
while again == True:
    score = int(input("Enter Score: "))
    if 0 <= score <= 100:
        scores.append(score)
        next = input("Do you want to enter another score\n y or n\n").strip()
        if next == "y":
            pass
        elif next == "n":
            again = False
        else:
            print("Invalid input try again")
    else:
        print("Invalid number.")

if len(scores) > 0:
    total = 0
    for num in scores:
        total += num
    average = total/len(scores)
    average = round(average, 3)
    if average >= 80:
        grade = "Grade: A"
    elif  70 <= average < 80:
        grade = "Grade: B"
    elif 60 <= average < 70:
        grade = "Grade: C"
    elif 50 <= average < 60:
        grade = "Grade: D"
    elif 0 <= average < 50:
        grade = "Grade: F"
    else:
        print("Invalid Number")
else:
    print("No results inputed")

print(f"Student: {name}")
print(f"Scores: {scores}")
print(f"Average: {average}")
print(f"Grade: {grade}")