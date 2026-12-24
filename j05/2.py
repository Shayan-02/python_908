correctNumber = 15

# iswinner = False

islosser = True

i = 3

while i:
    guess = int(input("enter a number: "))
    if guess == correctNumber:
        print("you win")
        # iswinner = True
        islosser = False
        break
    else:
        if correctNumber > guess:
            print("enter heigher number")
        else:
            print("enter lower number")
    i -= 1


# if not iswinner:
#     print("Game over")

if islosser:
    print("Game over")