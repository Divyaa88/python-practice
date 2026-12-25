#12.Exam Eligibility
# - Take attendance percentage and marks as input.
# - Eligible if attendance is at least 75 and marks are at least 35.
attendance=int(input("Enter your attendance: "))
marks=int(input("Enter your marks: "))
if attendance>=75 and marks>=35:
    print("you are eligible for exam!")
else:
    print("You are not eligible for exam!")