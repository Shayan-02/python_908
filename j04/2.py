user1 = input("user1:\nrock, paper, scissors: ")
user2 = input("user2:\nrock, paper, scissors: ")

if user1 == "rock" or user1 == "paper" or user1 == "scissors":
    if user2 == "rock" or user2 == "paper" or user2 == "scissors":
        if user1 == user2:
            print(f"user1 : {user1}\nuser2 : {user2}\n=> draw")
        elif user1 == "rock" and user2 == "paper":
            print(f"user1 : {user1}\nuser2 : {user2}\n=> {user2} wins")
        elif user1 == "rock" and user2 == "scissors":
            print(f"user1 : {user1}\nuser2 : {user2}\n=> {user1} wins")
        elif user1 == "paper" and user2 == "scissors":
            print(f"user1 : {user1}\nuser2 : {user2}\n=> {user2} wins")
        elif user1 == "paper" and user2 == "rock":
            print(f"user1 : {user1}\nuser2 : {user2}\n=> {user1} wins")
        elif user1 == "scissors" and user2 == "rock":
            print(f"user1 : {user1}\nuser2 : {user2}\n=> {user2} wins")
        elif user1 == "scissors" and user2 == "paper":
            print(f"user1 : {user1}\nuser2 : {user2}\n=> {user1} wins")
    else:
        print("user2 enter valid choice")
else:
    print("user1 enter valid choice")