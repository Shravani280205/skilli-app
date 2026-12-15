expenses = []

while True:
    amount = float(input("Enter expense amount (0 to stop): "))

    if amount == 0:
        break

    expenses.append(amount)

print("\nExpense Details")
print("Total Expense:", sum(expenses))
print("Number of Expenses:", len(expenses))