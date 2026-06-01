expenses = [
    {"amount": 100, "reason": "water bottle"},
    {"amount": 100000, "reason": "new mobile"}
]

print(" Welcome to Expense Tracker!")
print("Availabe Commands:")
print("1 - Add new expense")
print("2 - Show all expenses")
print("3 - Show total spent")
print("4 - Exit")

while True:
    choice = input("Enter your choice:")

    if choice =="1":
        amount = int(input("Enter the amount: "))
        reason = input("Enter the reason: ")
        expenses.append({"amount": amount, "reason": reason})
        print("Expense added!")


    elif choice =="2":
        print(expenses)

    elif choice =="3":
         total = sum(item["amount"] for item in expenses)
         print(f"Total spent: Rs {total}")

    elif choice =="4":
        print("Exiting the program....goodbye")
        break
    else:
        print("Invalid choice")

