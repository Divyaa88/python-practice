# Q25. Print pairs of equal numbers from two lists

list1 = [10, 20, 30, 40]
list2 = [30, 40, 50, 60]

for i in range(len(list1)):
    for j in range(len(list2)):
        if list1[i] == list2[j]:
            print(list1[i], list2[j])