# Project: Expense Tracker
# Lab 6
# Author: Hisham H. Muctar
# Section: DIT 3-7
# Installment 7: remembers and never crashes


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
    print("Made by: Hisham H. Muctar  |  Installment 7")
    print("=" * 40)


def ask_number(prompt):
    """Ask until the user types a number and return it as a float."""
    while True:
        try:
            return float(input(prompt))
        except ValueError:
            print("  Please enter a number, e.g. 4.50")


def load_expenses():
    """Load saved expenses from expenses.csv and return the list."""
    expenses = []
    try:
        with open("expenses.csv", "r") as f:
            for line in f:
                line = line.strip()
                if line == "":
                    continue
                parts = line.split(",")
                record = {
                    "item": parts[0],
                    "amount": float(parts[1]),
                    "category": parts[2]
                }
                expenses.append(record)
        print(f"Loaded {len(expenses)} saved expenses.")
    except FileNotFoundError:
        print("No saved expenses yet.")
    return expenses


def save_expenses(expenses):
    """Save all expenses to expenses.csv."""
    with open("expenses.csv", "w") as f:
        for exp in expenses:
            f.write(f"{exp['item']},{exp['amount']},{exp['category']}\n")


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
    """Ask for a new expense, add it to the list, and save to file."""
    item = input("Item? ").strip().replace(",", "")
    amount = ask_number("Amount? ")
    category = input("Category? ").strip().lower()

    record = {
        "item": item,
        "amount": amount,
        "category": category
    }
    expenses.append(record)
    save_expenses(expenses)
    print(f"  {size_message(amount)}")


def show_expenses(expenses):
    """Print every saved expense in a numbered list."""
    if len(expenses) == 0:
        print("  No expenses yet.")
        return

    num = 1
    for exp in expenses:
        print(f"  {num}. {exp['item']} ({exp['category']}):\t${exp['amount']:.2f}")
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
    print(f"  Subtotal:\t${subtotal:.2f}")
    print(f"  Tax ({tax_percent}%):\t${tax:.2f}")
    print(f"  Grand total:\t${total:.2f}")

    if total > budget:
        print(f"  Over budget by ${total - budget:.2f}!")
    elif total > (0.90 * budget):
        print(f"  Careful: only ${left:.2f} left.")
    else:
        print(f"  Within budget. ${left:.2f} left.")


def main():
    """Run the expense tracker program."""
    print_banner()
    expenses = load_expenses()

    name = input("What's your name? ").strip().title()
    tax_percent = ask_number("Tax rate %? ")
    budget = ask_number("Your budget? ")
    print(f"Welcome, {name}!\n")

    while True:
        print_menu()
        choice = input("Choose 1-4: ").strip()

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