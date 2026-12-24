i = 1
sum_numbers = 0
while i <= 3:
    a = int(input(f"enter number{i}: "))
    sum_numbers += a
    i += 1

avg_numbers = sum_numbers / 3
if avg_numbers == int(avg_numbers):
    print(int(avg_numbers))
else:
    print(f"{avg_numbers:.1f}")