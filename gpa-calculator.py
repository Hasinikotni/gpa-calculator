
subjects = int(input("Enter number of subjects: "))
total = 0

for i in range(subjects):
    marks = float(input(f"Enter marks for subject {i+1}: "))
    total += marks

average = total / subjects
gpa = average / 10   # simple conversion (100 marks → 10 GPA)

print("Your GPA is:", round(gpa, 2))
