def Calci():
    print("Simple Calculator")
    num1 = float(input("Enter first number: "))
    num2 = float(input("Enter second number: "))
    print("Select operation:")
    print("a. Addition (+)")
    print("b. Subtraction (-)")
    print("c. Multiplication (*)")
    print("d. Division (/)")
    choice = input("Enter choice (a/b/c/d): ")

    if choice == 'a' or choice == '+':
        result = num1 + num2
        op = '+'
    elif choice == 'b' or choice == '-':
        result = num1 - num2
        op = '-'
    elif choice == 'c' or choice == '*':
        result = num1 * num2
        op = '*'
    elif choice == 'd' or choice == '/':
        if num2 == 0:
            print("Error: Division by zero.")
            return
        result = num1 / num2
        op = '/'
    else:
        print("Invalid choice.")
        return

    print(f"{num1} {op} {num2} = {result}")

if __name__ == "__main__":
    Calci()