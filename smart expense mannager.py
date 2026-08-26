import os


FILE_NAME = "expenses.txt"


# --------------------------------------------------
# LOAD EXPENSES FROM FILE
# --------------------------------------------------

def load_expenses():
    expenses = []

    if not os.path.exists(FILE_NAME):
        return expenses

    try:
        with open(FILE_NAME, "r") as file:
            for line in file:
                line = line.strip()

                if line:
                    parts = line.split("|")

                    if len(parts) == 4:
                        expense = {
                            "amount": float(parts[0]),
                            "category": parts[1],
                            "description": parts[2],
                            "date": parts[3]
                        }

                        expenses.append(expense)

    except ValueError:
        print("⚠️ Error: Some data in the file is invalid.")

    except Exception as e:
        print("⚠️ Error loading expenses:", e)

    return expenses


# --------------------------------------------------
# SAVE EXPENSES TO FILE
# --------------------------------------------------

def save_expenses(expenses):

    try:
        with open(FILE_NAME, "w") as file:

            for expense in expenses:

                file.write(
                    f"{expense['amount']}|"
                    f"{expense['category']}|"
                    f"{expense['description']}|"
                    f"{expense['date']}\n"
                )

    except Exception as e:
        print("⚠️ Error saving expenses:", e)


# --------------------------------------------------
# ADD EXPENSE
# --------------------------------------------------

def add_expense(expenses):

    print("\n========== ADD EXPENSE ==========")

    while True:

        try:
            amount = float(input("Enter amount: ₹"))

            if amount <= 0:
                print("❌ Amount must be greater than 0.")
                continue

            break

        except ValueError:
            print("❌ Please enter a valid number.")

    category = input("Enter category: ").strip()

    while category == "":
        print("❌ Category cannot be empty.")
        category = input("Enter category: ").strip()

    description = input("Enter description: ").strip()

    while description == "":
        print("❌ Description cannot be empty.")
        description = input("Enter description: ").strip()

    date = input("Enter date (DD-MM-YYYY): ").strip()

    expense = {
        "amount": amount,
        "category": category,
        "description": description,
        "date": date
    }

    expenses.append(expense)

    save_expenses(expenses)

    print("\n✅ Expense added successfully!")


# --------------------------------------------------
# VIEW ALL EXPENSES
# --------------------------------------------------

def view_expenses(expenses):

    print("\n========== ALL EXPENSES ==========")

    if len(expenses) == 0:
        print("📭 No expenses found.")
        return

    print(
        f"{'No.':<5}"
        f"{'Amount':<12}"
        f"{'Category':<15}"
        f"{'Description':<25}"
        f"{'Date':<15}"
    )

    print("-" * 72)

    for i, expense in enumerate(expenses, start=1):

        print(
            f"{i:<5}"
            f"₹{expense['amount']:<11.2f}"
            f"{expense['category']:<15}"
            f"{expense['description']:<25}"
            f"{expense['date']:<15}"
        )


# --------------------------------------------------
# SEARCH EXPENSE
# --------------------------------------------------

def search_expense(expenses):

    print("\n========== SEARCH EXPENSE ==========")

    if len(expenses) == 0:
        print("📭 No expenses available.")
        return

    keyword = input("Enter category or description to search: ").lower()

    found = False

    for i, expense in enumerate(expenses, start=1):

        if (
            keyword in expense["category"].lower()
            or keyword in expense["description"].lower()
        ):

            print("\nExpense Found ✅")
            print("Number      :", i)
            print("Amount      : ₹", expense["amount"])
            print("Category    :", expense["category"])
            print("Description :", expense["description"])
            print("Date        :", expense["date"])

            found = True

    if not found:
        print("❌ No matching expense found.")


# --------------------------------------------------
# TOTAL EXPENSE
# --------------------------------------------------

def total_expense(expenses):

    print("\n========== TOTAL SPENDING ==========")

    if len(expenses) == 0:
        print("📭 No expenses available.")
        return

    total = 0

    for expense in expenses:
        total += expense["amount"]

    print(f"💰 Total Spending: ₹{total:.2f}")


# --------------------------------------------------
# CATEGORY-WISE EXPENSE
# --------------------------------------------------

def category_wise_expense(expenses):

    print("\n========== CATEGORY-WISE SPENDING ==========")

    if len(expenses) == 0:
        print("📭 No expenses available.")
        return

    categories = {}

    for expense in expenses:

        category = expense["category"]
        amount = expense["amount"]

        if category in categories:
            categories[category] += amount
        else:
            categories[category] = amount

    print()

    for category, amount in categories.items():

        print(f"{category:<20} ₹{amount:.2f}")


# --------------------------------------------------
# DELETE EXPENSE
# --------------------------------------------------

def delete_expense(expenses):

    print("\n========== DELETE EXPENSE ==========")

    if len(expenses) == 0:
        print("📭 No expenses available.")
        return

    view_expenses(expenses)

    while True:

        try:
            number = int(input("\nEnter expense number to delete: "))

            if number < 1 or number > len(expenses):
                print("❌ Invalid expense number.")
                continue

            break

        except ValueError:
            print("❌ Please enter a valid number.")

    deleted_expense = expenses.pop(number - 1)

    save_expenses(expenses)

    print("\n🗑️ Expense deleted successfully!")
    print(
        f"Deleted: ₹{deleted_expense['amount']} - "
        f"{deleted_expense['description']}"
    )


# --------------------------------------------------
# MAIN MENU
# --------------------------------------------------

def main():

    expenses = load_expenses()

    while True:

        print("\n")
        print("=" * 45)
        print("        💰 SMART EXPENSE MANAGER")
        print("=" * 45)

        print("1. ➕ Add Expense")
        print("2. 📋 View All Expenses")
        print("3. 🔍 Search Expense")
        print("4. 💰 Calculate Total Spending")
        print("5. 📊 Category-wise Spending")
        print("6. 🗑️ Delete Expense")
        print("7. 🚪 Save & Exit")

        print("=" * 45)

        choice = input("Enter your choice (1-7): ").strip()

        if choice == "1":

            add_expense(expenses)

        elif choice == "2":

            view_expenses(expenses)

        elif choice == "3":

            search_expense(expenses)

        elif choice == "4":

            total_expense(expenses)

        elif choice == "5":

            category_wise_expense(expenses)

        elif choice == "6":

            delete_expense(expenses)

        elif choice == "7":

            save_expenses(expenses)

            print("\n💾 Expenses saved successfully!")
            print("👋 Thank you for using Smart Expense Manager!")
            break

        else:

            print("\n❌ Invalid choice!")
            print("Please select a number between 1 and 7.")


# --------------------------------------------------
# PROGRAM START
# --------------------------------------------------

if __name__ == "__main__":
    main()