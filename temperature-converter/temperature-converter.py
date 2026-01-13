print('*** Welcome to Our Temperature Converter ***\n')             #Project title

while True:
    choice = input('Enter fahrenheit value (or q/Q to Quit): ')     # Input value or Exit 
    if choice.lower() == 'q':      
        print('Thank you, See you again!')
        break       # Loop break

    try:
        fahrenheit = float(choice)      # Input value convert to float
    except ValueError:                  # If user enters non-numeric input
        print('Invalid value, Please enter a number.')
        continue                        # Enter in next loop

    celcius = (fahrenheit-32)*5/9       # Temperature convert formula
    print('Celcius value is: ', round(celcius))     # Result in round value