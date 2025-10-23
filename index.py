# Program to calculate the customer's due amount

# Input: total bill and amount paid
total_bill = float(input("Enter the total bill amount: "))
amount_paid = float(input("Enter the amount paid by the customer: "))

# Calculate due amount
due_amount = total_bill - amount_paid

# Output result
if due_amount > 0:
    print(f"The customer still owes ${due_amount:.2f}.")
elif due_amount < 0:
    print(f"The customer overpaid by ${-due_amount:.2f}.")
else:
    print("The bill is fully paid. No amount due.")