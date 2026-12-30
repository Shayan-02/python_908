a = input().split()
b = input().split()

# valid = ["0", "1"]

counter = 0
if len(a) ==  len(b) == 8:
    for i in range(8):
        # if i in valid:
            if a[i] == b[i] == "1":
                counter += 1

print(counter)