import random
a=int(input("Guess a number between 1 to 10"))
b=random.randint(1,10)
n=0
while(n<3):
    if(a==b):
        print("You guessed it right!")
        break
    else:
        n=n+1
        if(n==3):
            print("You lost!. The correct number was", b)
        else:
            a=int(input(f"Try again! {3-n} attempts left: "))