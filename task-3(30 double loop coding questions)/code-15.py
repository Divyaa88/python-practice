# Q15. Check whether two lists contain at least one common element

list1 = [10, 20, 30, 40]
list2 = [50, 60, 30, 70]

for i in range(len(list1)):
    for j in range(len(list2)):
        if list1[i] == list2[j]:
            print("Common element:", list1[i])