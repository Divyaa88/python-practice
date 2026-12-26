# Q21. Print all possible combinations from two lists

list1 = [10, 20, 30]
list2 = [1, 2, 3]

for i in range(len(list1)):
    for j in range(len(list2)):
        print(list1[i], list2[j])
        