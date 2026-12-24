GAMEROUNDS = int(input("enter number of rounds: "))
user1_wins = 0
user2_wins = 0
i = GAMEROUNDS

print(GAMEROUNDS)

valid = ["rock", "paper", "scissors"]

while i:
    print(f"round {GAMEROUNDS - i + 1}")
    user1 = input("user1:\nrock, paper, scissors: ")
    user2 = input("user2:\nrock, paper, scissors: ")
    if user1.lower() in valid:
        if user2.lower() in valid:
            if user1 == user2:
                print(f"user1 : {user1}\nuser2 : {user2}\n=> draw")
            elif (
                (user1 == valid[0] and user2 == valid[1])
                or (user1 == valid[1] and user2 == valid[2])
                or (user1 == valid[2] and user2 == valid[0])
            ):
                print(f"user1 : {user1}\nuser2 : {user2}\n=> {user2} wins")
                user2_wins += 1
            else:
                print(f"user1 : {user1}\nuser2 : {user2}\n=> {user1} wins")
                user1_wins += 1
            print("-" * 30)
            i -= 1
        else:
            print("user2 enter valid choice")
    else:
        print("user1 enter valid choice")

print(f"""
----------------------------
user1 wins {user1_wins} rounds
user2 wins {user2_wins} rounds
users draw {GAMEROUNDS - (user1_wins + user2_wins)} rounds
----------------------------
""".strip())

if user1_wins > user2_wins:
    print("user1 wins the game")
elif user2_wins > user1_wins:
    print("user2 wins the game")
else:
    print("game was draw")
