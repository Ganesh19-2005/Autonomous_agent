# Step 4: Develop the Calculator's Core Logic
def calculate(num1, num2, operator):
    if operator == "+":
        return num1 + num2
    elif operator == "-":
        return num1 - num2
    elif operator == "*":
        return num1 * num2
    elif operator == "/":
        if num2 == 0:
            return "Error: Division by zero"
        else:
            return num1 / num2

# Step 5: Implement Input Handling
def get_input():
    while True:
        try:
            num1 = float(input("Enter the first number: "))
            operator = input("Enter the operator (+, -, *, /): ")
            num2 = float(input("Enter the second number: "))
            return num1, operator, num2
        except ValueError:
            print("Invalid input. Please enter numbers and operators.")

# Step 6: Design and Implement Display Logic
def display_result(num1, num2, operator):
    result = calculate(num1, num2, operator)
    if isinstance(result, str):
        return f"Error: {result}"
    else:
        return f"{num1} {operator} {num2} = {result}"

# Step 7: Test and Refine
while True:
    num1, operator, num2 = get_input()
    print(display_result(num1, num2, operator))