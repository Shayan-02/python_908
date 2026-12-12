start = int(input("enter start: "))
end = int(input("enter end: "))

print("start:", start)
print("end:", end)

i = start

while i <= end:
    if i % 15 == 0:
        print("fizzbazz")
    elif i % 3 == 0:
        print("fizz")
    elif i % 5 == 0:
        print("bazz")
    else:
        print(i)
    i += 1

print("start:", start)
print("end:", end)