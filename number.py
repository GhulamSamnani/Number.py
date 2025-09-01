# import random
# secret_num = random.randint(1,20)
# print('Think about any number between 1 to 20')
# for guess_num in range(1,7):
#     print('take a guess')
#     guess = int(input('>'))
#     if guess < secret_num:
#         print('Your number is low')
#     elif guess > secret_num:
#         print ('your num is too high')
#     else:
#         break
#     if guess == secret_num:
#         print('good job' , 'you got the actual' , str(guess) , 'guesses')
#     else:
#         print('Nope')


# This is a guess the number game.
import random
secret_number = random.randint(1, 20)
print('I am thinking of a number between 1 and 20.')

# Ask the player to guess 6 times.
for guesses_taken in range(1, 7):
    print('Take a guess.')
    guess = int(input('>'))

    if guess < secret_number:
        print('Your guess is too low.')
    elif guess > secret_number:
        print('Your guess is too high.')
    else:
        break  # This condition is the correct guess!

if guess == secret_number:
    print('Good job! You got it in ' + str(guesses_taken) + ' guesses!')
else:
    print('Nope. The number was ' + str(secret_number))