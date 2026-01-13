print('*** Welcome to Our Random Password Generator ***\n')     #Project title

import random
import string
import pyperclip

def generate_password():
    while True:
        try:
            length = int(input('Enter the length of password you want: '))  # User input
            if length <= 0:
                print('Please enter a positive number')
                continue
            break
        except ValueError:
            print('Invalid input! Numbers only.')

    lowerD = string.ascii_lowercase                    # String functions
    upperD = string.ascii_uppercase
    digitD = string.digits
    symbolD = string.punctuation

    combination = lowerD+upperD+digitD+symbolD         # Combination of all string
    x = random.sample(combination, length)             # Random function
    password = "".join(x)                              # Joint password without space
    print(f'\nYour Generated Password is: {password}')
    pyperclip.copy(password)                           # Password copied to clip board
    print('\nPassword copied to clipboard!')
while True:
    generate_password()                                            # Function call
    again = input('\nGenerate another password? (y/n): ').lower()    # Exit or continue
    if again == 'n':
        print('\nThanks for using Our Random Password Generator')
        break