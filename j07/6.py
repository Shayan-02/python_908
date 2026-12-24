lst = [
        "ali",
        "amir",
        "reza",
        "mohammad",
        "saeed",
        "sara",
        "ana",
        "mohammad",
        "eli"
    ]



lst.pop(4)
lst.pop()

for _ in lst:
    if _ == "mohammad":
        lst.remove(_)

lst.clear()

print(lst)

del lst

# print(lst)