#12.Take 10 ages and classify each as Child, Teenager, Adult, or Senior.
for i in range(10):
    age=int(input("Enter your age: "))
    if age>=60:
        print("person is a senior citizen")
    elif age>=20:
        print("person is an adult")    
    elif age>=13:
        print("person is a teenager")
    else:
        print("person is a child")    