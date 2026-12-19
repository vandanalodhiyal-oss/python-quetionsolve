import random

player_name=input("Enter your name:")

secret_number = random.randint(1,100)

chance=10
while chance>0:
    guess_the_number=int(input("Guess the Number"))
    chance=chance-1

    if guess_the_number==secret_number:
        print("You Won!")
        print(f"Congratulations{player_name}")

        if chance>=8:
            print("Legendary Winner!")

        elif chance>=5:
            print("Excellent Player!")

        else:
            print("Great Job")

        score=chance+1
        print(f"Score:{score}/10")
        break

    elif guess_the_number>secret_number:
        print("Hint: Guess a Lower Number")

    elif guess_the_number<secret_number:
        print("Hint: Guess a Higher Number")
        
    print(f"Number of chances left{chance}")

else:
    print("You Lose")
    print("Random Number:" ,secret_number)
