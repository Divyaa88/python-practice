#11.Take 10 marks as input and print Pass or Fail. Passing marks are 40.
for i in range(10):
    marks=int(input("Enter your numbers: "))
    if marks>=40:
        print("you are passed!")
    else:
        print("You are failed!")