# DECODELABS - PROJECT 2
# EXPENSE TRACKER

total = 0

print("===== EXPENSE TRACKER =====")
print("Enter your expenses one by one.")
print("Enter 'done' to calculate total.")

while True:
    expense = input("\nEnter expense amount: ")

    if expense.lower() == "done":
        break

    try:
        new_expense = float(expense)

        if new_expense < 0:
            print("Please enter a positive amount.")
            continue

        total = total + new_expense

        print("Expense added successfully!")
        print("Current Total: Rs.", total)

    except ValueError:
        print("Invalid input! Enter a number or 'done'.")

print("\n===== EXPENSE SUMMARY =====")
print("Total Spent: Rs.", round(total, 2))
print("Thank you for using Expense Tracker!")