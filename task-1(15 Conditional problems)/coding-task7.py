#Q7. Grade Calculator
#Take marks as input.
#90 and above → A Grade
#75–89 → B Grade
#60–74 → C Grade
#40–59 → D Grade
#Below 40 → Fail

marks=int(input("Enter your marks: "))
if marks>=90:
    print("A grade")
elif marks>=75:
    print("B grade") 
elif marks>=60:
    print("C grade")
elif marks>=40:
    print("D grade")
else:
    print("Fail")