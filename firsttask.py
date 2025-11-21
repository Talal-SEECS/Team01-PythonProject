# Program by Talal

def Talal_calculator(a, b):
    """
    A smart calculator function that performs addition, subtraction,
    multiplication, and division on two numbers.
    """
    try:
        print(f"\nCalculating results for numbers: {a} and {b}\n")
        print(f"Addition: {a} + {b} = {a + b}")
        print(f"Subtraction: {a} - {b} = {a - b}")
        print(f"Multiplication: {a} * {b} = {a * b}")
        if b != 0:
            print(f"Division: {a} / {b} = {a / b}")
        else:
            print("Division: Cannot divide by zero!")
    except Exception as e:
        print(f"An error occurred: {e}")

# Main program
while True:
    try:
        num1 = float(input("Enter first number: "))
        num2 = float(input("Enter second number: "))
        huzaifa_calculator(num1, num2)
    except ValueError:
        print("Invalid input! Please enter numeric values only.")
    
    again = input("\nDo you want to calculate again? (y/n): ")
    if again.lower() != 'y':
        print("Thank you for using Huzaifa's smart calculator!")
        break
