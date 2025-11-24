# A simple calculator with the following features: +, -, *, /, ^

operator = input("Enter an operator (+, -, /, *): ")
num1 = float(input("Enter 1st number: "))
num2 = float(input("Enter 2nd number"))


if operator == "+":
    result = num1 + num2
    print(result)

elif operator == "-":
    result = num1 - num2
    print(result)

elif operator == "/":
    result = num1 / num2
    print(result)

elif operator == "*":
    result = num1 * num2
    print(result)

else:
    print(f"{operator} Is not a valid operator")

# def calculator():
#     print("Calculator")
#     print("Operations")
#     print("1. Addition (+)")
#     print("2. Subtraction (-)")
#     print("3. Division (/)")
#     print("4. Multiplication (*)")
#     print("5. Exponentiation (**) ")
#
#     while True:
#         choice = input("Enter operation (1-5) or q to quit: ")
#         if choice == 'q':
#             break
#
#         if choice not in ['1', '2', '3', '4', '5']:
#             print("Invalid choice. Please try again.")
#             continue
#
#         num1 = float(input("Enter first number: "))
#         num2 = float(input("Enter second number: "))
#
#         if choice == 1:
#             print(f"{num1} + {num2} = {num1} + {num2}")
#
#         elif choice == 2:
#             print(f"{num1} - {num2} = {num1} - {num2}")
#
#         if choice == '1':
#             print(f"{num1} + {num2} = {num1 + num2}")
#         elif choice == '2':
#             print(f"{num1} - {num2} = {num1 - num2}")
#         elif choice == '3':
#             print(f"{num1} × {num2} = {num1 * num2}")
#         elif choice == '4':
#             if num2 != 0:
#                 print(f"{num1} / {num2} = {num1 / num2}")
#             else:
#                 print("Error: Division by zero!")
#         elif choice == '5':
#             print(f"{num1} ** {num2} = {num1 ** num2}")
# if __name__ == "__main__":
#     calculator()
#
#
#
#
#
#
#
