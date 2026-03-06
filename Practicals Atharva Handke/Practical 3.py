principal = float(input("Enter Principal: "))
rate = float(input("Enter Rate of Interest: "))
time = float(input("Enter Time (in years): "))

simple_interest = (principal * rate * time) / 100
amount = principal + simple_interest

print("Simple Interest =", simple_interest)
print("Total Amount =", amount)
