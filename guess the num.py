import random
n=random.randint(1,20)
guess=int(input("guess a number from 1 to 20"))
print(n,guess)
if n == guess:
    print("Congratulations!! /n You Won")
else:
    print("Better luck next time")