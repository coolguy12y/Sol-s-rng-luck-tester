import random

chance = int(input("1/"))
attempts = 0
rgd = chance + 1
while True:
    something = random.randint(1, rgd)
    attempts += 1
    if something == chance:
        print(f"It took you {attempts} attempts to get a 1 in {chance} chance!")
        break
