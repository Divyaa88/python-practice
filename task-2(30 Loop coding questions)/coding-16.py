#16.Take 10 temperatures and classify them as Cold (below 15), Normal (15–30), or Hot (above 30).
for i in range(10):
    temp=int(input("Enter your temperature: "))
    if temp>30:
        print(temp, " is hot!")
    elif temp>=15:
        print(temp, " is Normal!")
    else:
        print(temp, " is Cold!")