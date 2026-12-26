# Q22. Print elements from the first list that are also in the second list

list1 = [10, 20, 30, 40]
list2 = [20, 40, 50, 60]

for i in range(len(list1)):
    for j in range(len(list2)):
        if list1[i] == list2[j]:
            print(list1[i])