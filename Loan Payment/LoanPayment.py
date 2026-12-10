#Loanpayment.py

"""This program takes the amount of loan, the number of loan years, and the
interest rate to calculate total spent on the loan, how much each monthely payment
would be, and how much interest was paid."""

def loan_payment (P,i,t):
    R = (P * (i / 12)) / (1 - (1 + (i /12)) ** (-12 * t))
    return R

amount = float(input("How much was your total loan for?"))

rate = float(input("What was your interest rate on the loan as a decimal?"))

time = int(input("Enter the number of years for the loan?"))

monthly_pay = loan_payment(amount, rate, time)

print(f"\n The monthly payment will be ${monthly_pay:.2f}")

total_pay = monthly_pay * 12 * time

print(f" The total payment over {time} years would be ${total_pay:.2f}")
print(f" The total amount of interest paid over {time} years is {(monthly_pay * 12 * time) - amount:.2f} ")

print("Loan Amorization table:")

print("\n Month \t\t Interest Payment \t\t Principal Payment \t\t Remaining Balance")

for month in range(time * 12):
    
    
    i_payment = (rate * (1 / 12) * amount)
    
    princ_pay = monthly_pay - i_payment
    
    amount = amount - princ_pay
    
    
    print(f"{month + 1:<13} ${i_payment:<22.2f} ${princ_pay:<24.2f} ${amount:.2f}")
    