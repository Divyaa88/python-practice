# 4. Check Voting Eligibility
# - Create a function voting(age).
# - If age is 18 or above, print eligible; otherwise, print not eligible.

def voting(age):
    if age>=18:
        print("You are eligible for vote")
    else:
        print("You are not eligible")

voting(18)
voting(12)
voting(67)