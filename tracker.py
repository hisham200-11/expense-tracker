# Project: Expense Tracker
# Lab 6
# Author: Hisham H. Muctar
# Section: DIT 3-7
# Installment 6: every job a function


def print_banner():
    """Print the program title banner."""
    print("=" * 40)
    print("\t     EXPENSE TRACKER")
    print("\tKnow where your money goes.")
    print("=" * 40 + "\n")


def print_menu():
    """Print the main menu options."""
    print("MAIN MENU")
    print("  [1] Add an expense")
    print("  [2] View all expenses")
    print("  [3] Show total spent")
    print("  [4] Exit")


def print_footer(name):
    """Print the goodbye message and footer."""
    print(f"Goodbye, {name}!")
    print("-" * 40)
    print("Made by: Hisham H. Muctar  |  Installment 6")
    print("=" * 40)


def calculate_tax(subtotal, tax_percent):
    """Return the tax amount for a subtotal."""
    return subtotal * (tax_percent / 100)


def size_message(amount):
    """Return a message describing the expense size."""
    if amount > 200:
        return "Huge expense - are you sure?"
    elif amount > 100:
        return "Big expense."
    elif amount > 50:
        return "Moderate expense."
    else:
        return "Small expense."


def add_expense(expenses):
    """Ask for a new expense and add it to the list."""
    item = input("Item? ")
    amount = float(input("Amount? "))
    category = input("Category? ")

    record = {
        "item": item,
        "amount": amount,
        "category": category
    }
    expenses.append(record)
    print(f"  {size_message(amount)}")


def show_expenses(expenses):
    """Print every saved expense in a numbered list."""
    if len(expenses) == 0:
        print("  No expenses yet.")
        return

    num = 1
    for exp in expenses:
        print(f"  {num}. {exp['item']} ({exp['category']}):\t${exp['amount']}")
        num += 1


def show_total(expenses, tax_percent, budget):
    """Calculate and print the totals and budget status."""
    count = len(expenses)
    subtotal = 0
    for exp in expenses:
        subtotal += exp["amount"]

    tax = calculate_tax(subtotal, tax_percent)
    total = subtotal + tax
    left = budget - total

    print(f"  Expenses:\t{count}")
    print(f"  Subtotal:\t${subtotal}")
    print(f"  Tax ({tax_percent}%):\t${tax}")
    print(f"  Grand total:\t${total}")

    if total > budget:
        print(f"  Over budget by ${total - budget}!")
    elif total > (0.90 * budget):
        print(f"  Careful: only ${left} left.")
    else:
        print(f"  Within budget. ${left} left.")


def main():
    """Run the expense tracker program."""
    print_banner()

    name = input("What's your name? ")
    tax_percent = float(input("Tax rate %? "))
    budget = float(input("Your budget? "))
    print(f"Welcome, {name}!\n")

    expenses = []

    while True:
        print_menu()
        choice = input("Choose 1-4: ")

        if choice == "1":
            add_expense(expenses)
        elif choice == "2":
            show_expenses(expenses)
        elif choice == "3":
            show_total(expenses, tax_percent, budget)
        elif choice == "4":
            print_footer(name)
            break
        else:
            print("  Please choose 1, 2, 3 or 4.")


main()