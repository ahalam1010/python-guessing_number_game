import random
num = input("Enter a number: ")

if num.isdigit():
    num = int(num)

    if num <= 0:
        print("Please enter a positive number")
        quit()
else:
    print("Please Enter a Number Next Time :)")
    quit()

random_num = random.randint(0, num)
print(random_num)
guesses = 0

while True:
    guesses += 1
    user_guess = input("Guess a number: ")
    if user_guess.isdigit():
        user_guess = int(user_guess)
    else:
        print("Please enter a number :)")
        continue

    if user_guess == random_num:
        print("You guessed the number")
        break
    elif user_guess > random_num:
        print("You guessed higher than the number")
    else:
        print("You guessed lower than the number")


print(f"you guesses {guesses} times")
