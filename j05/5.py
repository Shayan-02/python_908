correctNumber = 15
start = 10
end = 20
islosser = True
i = 3
# game_round = 1


while i:
    print("your number must be between 10 and 20")
    guess = int(input(f"enter your choice\nround{3 - i + 1} :"))
    if start <= guess and guess <= end: # if start <= guess <= end:
        if guess == correctNumber:
            print("you win")
            islosser = False
            break
        else:
            if correctNumber > guess:
                print("enter heigher number")
            else:
                print("enter lower number")
        i -= 1
    else:
        print("enter valid number between 10 and 20")
else:
    print("Game over")