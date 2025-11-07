print("WELCOME to the Tax Calculator!")

income = float(input("Enter your yearly income: "))

if income < 0:
    print("Income cannot be negative.")
elif income <= 10000:
    tax = 0
    print("You don't need to pay any tax.")
elif income <= 30000:
    tax = income * 0.10
    print("You will pay 10% tax.")
elif income <= 60000:
    tax = income * 0.20
    print("You will pay 20% tax.")
else:
    tax = income * 0.30
    print("You will pay 30% tax.")

print("Your total tax is:", tax, "USD")
