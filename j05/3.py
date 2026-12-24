correctNumber = 15
iswinner = False
# islosser = True
i = 3

while i:
    guess = int(input("enter a number: "))
    if guess == correctNumber:
        iswinner = True
        # islosser = False
        break
    else:
        if correctNumber > guess:
            print("enter heigher number")
        else:
            print("enter lower number")
    i -= 1

if iswinner:
    print("You win")
else:
    print("Game over")

# if islosser:
#     print("Game over")
# else:
#     print("you win")