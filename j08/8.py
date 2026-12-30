lst = [1, 1, 2, 1, 2, 3, 1, 2, 3, 3, 3, 4, 4, 2, 5, 5, 4, 5]
lst2 = []

print(len(lst))

# s = set(lst)

# print(s)

for i in lst:
    if i not in lst2:
        lst2.append(i)

print(lst2)