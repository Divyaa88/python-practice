# 8. Find Grade
# - Create a function grade(marks).
# - 90 and above → A
# - 75–89 → B
# - 60–74 → C
# - Below 60 → D

def grade(marks):
    if marks>=90:
        print("A grade")
    elif marks>=75:
        print("B grade")
    elif marks>=60:
        print("C grade")
    else:
        print("D grade")
    
grade(59)
grade(61)
grade(74)
grade(76)
grade(89)
grade(91)