
def add(x, y):
    return x + y

def subtract(x, y):
    return x - y

def multiply(x, y):
    return x * y

def divide(x, y):
    if y == 0:
        return "Error! Division by zero is not allowed."
    return x / y

def calculator():
    print("--- Simple Calculator ---")
    
    while True:
        try:
            num1 = float(input("\nEnter the first number: "))
            num2 = float(input("Enter the second number: "))
        except ValueError:
            print("Invalid input! Please enter numbers only.")
            continue

        print("\nSelect Operation:")
        print("1. Add (+)")
        print("2. Subtract (-)")
        print("3. Multiply (*)")
        print("4. Divide (/)")
        
        choice = input("Enter choice (1/2/3/4) or the operator (+/-/*//): ")

        if choice in ('1', '+'):
            print(f"Result: {num1} + {num2} = {add(num1, num2)}")
        elif choice in ('2', '-'):
            print(f"Result: {num1} - {num2} = {subtract(num1, num2)}")
        elif choice in ('3', '*'):
            print(f"Result: {num1} * {num2} = {multiply(num1, num2)}")
        elif choice in ('4', '/'):
            print(f"Result: {num1} / {num2} = {divide(num1, num2)}")
        else:
            print("Invalid operation selection!")

        next_calculation = input("\nDo you want to perform another calculation? (yes/no): ").lower()
        if next_calculation != 'yes' and next_calculation != 'y':
            print("Thank you for using the calculator! Goodbye.")
            break

if __name__ == "__main__":
    calculator()
