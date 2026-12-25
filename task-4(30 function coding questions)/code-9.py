# 9. Check Leap Year
# - Create a function leapyear(year).
# - Check whether the given year is a leap year.

def leapyear(year):
    if year % 400 == 0:
        print("Leap year")
    elif year % 100 == 0:
        print("Not a leap year")
    elif year % 4 == 0:
        print("Leap year")
    else:
        print("Not a leap year")

leapyear(1900)
leapyear(2000)
leapyear(2024)
leapyear(2026)