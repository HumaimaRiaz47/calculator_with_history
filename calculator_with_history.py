HISTORY_FILE = 'history.txt'

def show_history():
    file = open(HISTORY_FILE, 'r')
    lines = file.readlines()
    if len(lines) == 0:
        print('no history found')
    else:
        for line in lines:
            print(line.strip())
    file.close()

def clear_history():
    file = open(HISTORY_FILE,'w')
    file.close()
    print('History cleared.')

def save_history(equation, result):
    file = open(HISTORY_FILE, 'a')
    file.write(equation + '=' + str(result) + '\n')
    file.close()

def calculate(user_input):
    parts = user_input.split()
    if len(parts) != 3:
        print('invalid input. use format 6 + 4')
        return

    num1 = float(parts[0])
    op = parts[1]
    num2 = float(parts[2])

    if op == '+':
        result = num1 + num2
    elif op == '-':
        result = num1 - num2 
    elif op == '*':
        result = num1 * num2
    elif op == '/':
        if num2 == 0:
            print('undefined')
        else:
            result = num1/num2
    else:
        print('Inavlid operator: only these allow + - * /')
        return
    
    if int(result) == result:
        result = int(result)

    print('Result: ', result)
    save_history(user_input, result)

def main():
    print('''---Simple Calculator
        type history 
        clear
        exit
     ''')

    while True:
        user_input = input('enter the calculation command or history, clear history')
        if user_input == 'exit':
            print('Good Bye')
            break
        elif user_input == 'history':
            show_history()
        elif user_input == 'clear':
            clear_history()
        else:
            calculate(user_input)


main()

