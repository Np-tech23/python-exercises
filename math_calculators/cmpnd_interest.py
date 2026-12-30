principal = float(input("Enter the principal amount: "))
rate = float(input("Enter the annual interest rate (in %): "))
time = float(input("Enter the time period (in years): "))

while principal < 0:
    print("Please enter a non-negative value for principal.")
    principal = float(input("Enter the principal amount: "))
    
while rate < 0:
    print("Please enter a non-negative value for rate.")
    rate = float(input("Enter the annual interest rate (in %): "))
    
while time < 0:
    print("Please enter a non-negative value for time.")
    time = float(input("Enter the time period (in years): "))
    
amount = principal * pow((1 + rate / 100),time)
print(f"The compound interest is: {amount:.2f}")
