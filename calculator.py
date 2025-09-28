def calculate():
    try:
        num1 = float(input('Enter first number: '))
        op = input('Enter operation (+, -, *, /): ')
        num2 = float(input('Enter second number: '))
        if op == '+':
            result = num1 + num2
        elif op == '-':
            result = num1 - num2
        elif op == '*':
            result = num1 * num2
        elif op == '/':
            result = num1 / num2
        else:
            print('Unsupported operation')
            return
        print(f'Result: {result}')
    except Exception as e:
        print('Error:', e)

if __name__ == '__main__':
    calculate()
