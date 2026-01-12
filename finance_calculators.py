import math
def calculator():
    print("Choose a calculation:")
    print("1. Addition")
    print("2. Subtraction")
    print("3. Multiplication")
    print("4. Division")

    choice = input("Enter choice (1/2/3/4): ")

    num1 = float(input("Enter first number: "))
    num2 = float(input("Enter second number: "))

    if choice == '1':
        print(f"Result: {num1} + {num2} = {num1 + num2}")
    elif choice == '2':
        print(f"Result: {num1} - {num2} = {num1 - num2}")
    elif choice == '3':
        print(f"Result: {num1} * {num2} = {num1 * num2}")
    elif choice == '4':
        if num2 != 0:
            print(f"Result: {num1} / {num2} = {num1 / num2}")
        else:
            print("Error: Division by zero is not allowed.")
    else:
        print("Invalid choice. Please select 1, 2, 3, or 4.")

# Run the calculator
calculator()
investment - to calculate the amount of interest you'll earn on your investment
def main():
    print("Choose a calculation:")
    print("investment - to calculate the amount of interest you'll earn on your investment")
    print("bond       - to calculate the amount you'll have to pay on a home loan")

    choice = input("\nEnter either 'investment' or 'bond': ").lower()

    if choice == "investment":
        principal = float(input("Enter the amount you are depositing: "))
        rate = float(input("Enter the interest rate (as %): ")) / 100
        years = int(input("Enter the number of years: "))
        interest_type = input("Do you want 'simple' or 'compound' interest? ").lower()

        if interest_type == "simple":
            total = principal * (1 + rate * years)
        elif interest_type == "compound":
            total = principal * (1 + rate) ** years
        else:
            print("Invalid interest type selected.")
            return

        print(f"\nYour investment will be worth: {total:.2f}")

    elif choice == "bond":
        house_value = float(input("Enter the present value of the house: "))
        rate = float(input("Enter the annual interest rate (as %): ")) / 100
        months = int(input("Enter the number of months to repay the bond: "))

        monthly_rate = rate / 12
        repayment = (monthly_rate * house_value) / (1 - (1 + monthly_rate) ** (-months))

        print(f"\nYour monthly repayment will be: {repayment:.2f}")

    else:
        print("Invalid choice. Please enter 'investment' or 'bond'.")

# Run the program
main()
bond - to calculate the amount you'll have to pay on a home loan
def main():
    print("Choose a calculation:")
    print("investment - to calculate the amount of interest you'll earn on your investment")
    print("bond       - to calculate the amount you'll have to pay on a home loan")

    choice = input("\nEnter either 'investment' or 'bond': ").lower()

    if choice == "investment":
        principal = float(input("Enter the amount you are depositing: "))
        rate = float(input("Enter the interest rate (as %): ")) / 100
        years = int(input("Enter the number of years: "))
        interest_type = input("Do you want 'simple' or 'compound' interest? ").lower()

        if interest_type == "simple":
            total = principal * (1 + rate * years)
        elif interest_type == "compound":
            total = principal * (1 + rate) ** years
        else:
            print("Invalid interest type selected.")
            return

        print(f"\nYour investment will be worth: {total:.2f}")

    elif choice == "bond":
        house_value = float(input("Enter the present value of the house: "))
        rate = float(input("Enter the annual interest rate (as %): ")) / 100
        months = int(input("Enter the number of months to repay the bond: "))

        monthly_rate = rate / 12
        repayment = (monthly_rate * house_value) / (1 - (1 + monthly_rate) ** (-months))

        print(f"\nYour monthly repayment will be: {repayment:.2f}")

    else:
        print("Invalid choice. Please enter 'investment' or 'bond'.")

# Run the program
main()
def main():
    print("Choose a calculation:")
    print("investment - to calculate the amount of interest you'll earn on your investment")
    print("bond       - to calculate the amount you'll have to pay on a home loan")

    choice = input('\nEnter either "investment" or "bond" from the menu above to proceed: ').lower()

    if choice == "investment":
        principal = float(input("Enter the amount you are depositing: "))
        rate = float(input("Enter the interest rate (as %): ")) / 100
        years = int(input("Enter the number of years: "))
        interest_type = input("Do you want 'simple' or 'compound' interest? ").lower()

        if interest_type == "simple":
            total = principal * (1 + rate * years)
        elif interest_type == "compound":
            total = principal * (1 + rate) ** years
        else:
            print("Invalid interest type selected.")
            return

        print(f"\nYour investment will be worth: {total:.2f}")

    elif choice == "bond":
        house_value = float(input("Enter the present value of the house: "))
        rate = float(input("Enter the annual interest rate (as %): ")) / 100
        months = int(input("Enter the number of months to repay the bond: "))

        monthly_rate = rate / 12
        repayment = (monthly_rate * house_value) / (1 - (1 + monthly_rate) ** (-months))

        print(f"\nYour monthly repayment will be: {repayment:.2f}")

    else:
        print("Invalid choice. Please enter 'investment' or 'bond'.")

# Run the program
main()
Enter either "investment" or "bond" from the menu above to proceed:
def calculate_investment():
    # Fixed interest rate
    r = 0.08  
    
    # User inputs
    P = float(input("Enter the amount you are depositing: "))
    t = int(input("Enter the number of years you are investing: "))
    
    # Compound interest formula
    A = P * (1 + r) ** t
    
    # Print the answer
    print(f"\nThe total amount after {t} years at 8% interest will be: {A:.2f}")

# Run the program
calculate_investment()
The total amount after 5 years at 8% interest will be: 1469.33
def compare_interest():
    # Fixed interest rate
    r = 0.08  
    
    # User inputs
    P = float(input("Enter the amount you are depositing: "))
    t = int(input("Enter the number of years you are investing: "))
    
    # Simple interest formula: A = P * (1 + r*t)
    A_simple = P * (1 + r * t)
    
    # Compound interest formula: A = P * (1 + r)^t
    A_compound = P * (1 + r) ** t
    
    # Print both results
    print(f"\nWith simple interest at 8% for {t} years:")
    print(f"Total amount = {A_simple:.2f}")
    
    print(f"\nWith compound interest at 8% for {t} years:")
    print(f"Total amount = {A_compound:.2f}")
    
    # Show the difference
    difference = A_compound - A_simple
    print(f"\nDifference between compound and simple interest = {difference:.2f}")

# Run the program
compare_interest()
def bond_repayment():
    # User inputs
    P = float(input("Enter the present value of the house: "))
    annual_rate = float(input("Enter the annual interest rate (as %): ")) / 100
    n = int(input("Enter the number of months to repay the bond: "))
    
    # Monthly interest rate
    i = annual_rate / 12
    
    # Bond repayment formula
    repayment = (i * P) / (1 - (1 + i) ** (-n))
    
    # Print result
    print(f"\nYour monthly repayment will be: {repayment:.2f}")

# Example run
bond_repayment()
