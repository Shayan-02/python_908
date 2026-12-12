t = int(input("enter temp: "))

if t <= 0:
    print("ice")
else:
    if 0 < t < 100:
        print("water")
    else:
        print("steam")


if t <= 0:
    print("ice")
elif 0 < t < 100:
        print("water")
# else:
elif t >= 100:
        print("steam")