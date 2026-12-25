#18.Take 10 salary values and classify them as Low (below 20,000), Medium (20,000–50,000), or High (above 50,000).
for i in range(10):
    salary=int(input("Enter your salary: "))
    if salary>50000:
        print("Your salary is High")
    elif salary>=20000:
        print("Your salary is Medium")
    else:
        print("Your salary is Low")