a=str(input("enter y if you wanna play the game : "))
if a=="y":
    for i in range (1,6):
        b=int(input(f"guess a number from 1 to 10 you have {6-i} chances left : "))
        import random
        num=random.randint(1,10)
        if b==num:
            print("you guessed it correct it's ",num)
            print("you WIN")
            break
        else:
            print("it's wrong the correct answer is ",num)
    print("GAME OVER")
else:
    print("bye bye")