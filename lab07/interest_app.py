
import locale
from interest import investment_value, years_to_reach_goal

# Set the currency formatting
try:
    locale.setlocale(locale.LC_ALL, "en_US.UTF-8")
except locale.Error:
    locale.setlocale(locale.LC_ALL, "")


def format_currency(amount):
    try:
        return locale.currency(amount, grouping=True)
    except ValueError:
        return f"${amount:,.2f}"


print("Welcome to the interest app!")

while True:
    print("\nWhat would you like to calculate?")
    print("1. Final investment balance")
    print("2. Years to reach a financial goal")
    print("3. Quit")

    choice = input("Enter your choice: ")

    if choice == "3":
        print("Thanks for using the interest app!")
        break

    if choice not in ("1", "2"):
        print("Please enter a valid choice.")
        continue

    try:
        start = float(input("Starting balance: $"))
        interest_rate = float(input("Annual interest rate (%): ")) / 100
        tax_rate = float(input("Tax rate (%): ")) / 100
        deposit = float(input("Annual deposit: $"))

        print("\nCompounding frequency:")
        print("1 = Annually")
        print("2 = Semi-annually")
        print("4 = Quarterly")
        print("12 = Monthly")
        print("365 = Daily")

        n = int(input("Times compounded per year: "))

        if choice == "1":
            years = int(input("Number of years: "))

            if years < 0:
                raise ValueError("Years cannot be negative")

            result = investment_value(
                start, interest_rate, tax_rate,
                deposit, years, n
            )

            print(f"\nFinal balance: {format_currency(result)}")

        elif choice == "2":
            goal = float(input("Financial goal: $"))

            years = years_to_reach_goal(
                start, interest_rate, tax_rate,
                deposit, goal, n
            )

            print(f"\nIt will take {years} years to reach your goal.")

    except ValueError as error:
        print(f"Error: {error}")
