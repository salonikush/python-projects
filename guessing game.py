import random

secret = random.randint(1,100)

tries = 0
while True:
    guess = int(input("guess the number: "))
    tries = tries + 1
    if guess > secret:
        print("too high")
    elif guess < secret:
        print("too low")
    else:
        print(f"correct! You took {tries} tries")
        break

   