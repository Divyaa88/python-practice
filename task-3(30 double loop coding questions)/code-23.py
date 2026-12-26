# Q23. Find common elements that are even

list1 = [2, 5, 6, 8, 10]
list2 = [4, 6, 8, 9, 10]

for i in range(len(list1)):
    for j in range(len(list2)):
        if list1[i] == list2[j] and list1[i] % 2 == 0:
            print(list1[i])