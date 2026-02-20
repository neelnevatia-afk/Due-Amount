
def calculate_due(total_bill, amount_paid):
    due = total_bill - amount_paid
    if due < 0:
        print("Customer has overpaid. Extra amount:", abs(due))
    elif due == 0:
        print("Bill fully paid. No due amount.")
    else:
        print("Customer still owes:", due)
# Example usage
total_bill = float(input("Enter the total bill amount: "))  
amount_paid = float(input("Enter the amount paid by the customer: "))
calculate_due(total_bill, amount_paid)