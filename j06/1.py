sum_numbers = 0
tedad = 0
run = True
while run:
    a = int(input(f"enter number{tedad + 1}: "))
    if a == 0:
        run = False
    else:
        sum_numbers += a
        tedad += 1

if tedad == 0:
    print("No numbers were entered.")
else:
    avg_numbers = sum_numbers / tedad
    if avg_numbers == int(avg_numbers):
        print(int(avg_numbers))
    else:
        print(f"{avg_numbers:.1f}")