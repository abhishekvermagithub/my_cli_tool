print('*** Welcome to Our Calculator ***\n')         #Project title

while True:
    choice = input('Choose Operator: +, -, *, / (or q/Q to Quit): ').lower()   #User input
    if choice not in ['+', '-', '*', '/', 'q']:
        print('Invalid operator! Choose + - * /')
        continue

    if choice == 'q':                                # for exit from program
        print('Thank you, See you again!')
        break
    try:
        num1 = int(input('Enter your First number: '))
        num2 = int(input('Enter your Second number: '))
    except ValueError:
        print('Invalid input! Numbers only.')
        continue
    
    if choice=='+':             # sum of numbers
        print(num1+num2)
    elif choice=='-':           # substract of numebrs
        print(num1-num2)
    elif choice=='*':           # multiply of numbers
        print(num1*num2)
    elif choice=='/':           # divide by numbers
        if num2 == 0:
            print('Cannot divide by zero')
        else:
            print(num1/num2)