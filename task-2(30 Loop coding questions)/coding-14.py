#14.Take 10 marks and assign grades:
# - 90+ → A
# - 75–89 → B
# - 50–74 → C
# - Below 50 → Fail
for i in range(10):
    marks=int(input("Enter your marks: "))
    if marks>=90:
        print("A grade")
    elif marks>=75:
        print("B grade")
    elif marks>=50:
        print("C grade")
    else:
        print("Fail")
