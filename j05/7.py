correctNumber = 15
start = 10
end = 20
islosser = True
# game_round = 1

level_text = """
1. easy -> 5 chances
2. medium -> 4 chances
3. hard -> 3 chances
: 
""".strip()
level = input(level_text)

if level == "1" or level.upper() == "EASY": i = 5
elif level == "2" or level.lower() == "medium": i = 4
elif level == "3" or level.lower() == "hard": i = 3
else: print("enter valid input")

game_round = i

print(f"you have {game_round} chances in game")

while i:
    print("your number must be between 10 and 20")
    guess = int(input(f"enter your choice\nround{game_round - i + 1} :"))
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