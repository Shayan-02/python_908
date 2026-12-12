# a = 10
# b = 5

# print("b > a" if b >= a else "a > b")

# if b >= a: print("b > a")
# else: print("a > b")

n = int(input("enter a number: "))

print("+" if n >= 0 else "-", end=" , ")
print("odd" if n % 2 else "even")