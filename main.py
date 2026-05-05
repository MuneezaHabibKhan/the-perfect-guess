import random
n = random.randint(1,100)
a = -1
guesses = 0
while(a != n):
    guesses += 1
    a = int(input(f"Guess the Number:"))
    if (a > n):
        print("Lower number please.") 
    else:
        print("Higher number please.") 

print(f"You have Guessed the correct number that is {n}, in {guesses} attempts")
