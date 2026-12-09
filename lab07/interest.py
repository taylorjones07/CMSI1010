
# Calculate investment value with interest, taxes, and deposits
def investment_value(start, interest_rate, tax_rate, deposit,
                     years, n=1):
    if n <= 0 or not isinstance(n, int):
        raise ValueError("Compounding frequency must be a positive integer")

    balance = start

    for _ in range(years):
        for _ in range(n):
            interest_earned = balance * (interest_rate / n)
            taxes = interest_earned * tax_rate
            balance += interest_earned - taxes

        balance += deposit

    return balance


# Calculate how many years it takes to reach a goal
def years_to_reach_goal(start, interest_rate, tax_rate,
                        deposit, goal, n=1):
    if n <= 0 or not isinstance(n, int):
        raise ValueError("Compounding frequency must be a positive integer")

    years = 0
    balance = start

    while balance < goal:
        previous_balance = balance

        for _ in range(n):
            interest_earned = balance * (interest_rate / n)
            taxes = interest_earned * tax_rate
            balance += interest_earned - taxes

        balance += deposit
        years += 1

        if balance <= previous_balance or years >= 10000:
            if balance < goal:
                raise ValueError("The goal cannot be reached within the simulation")

    return years


# Calculate compound interest without loops
def fast_investment_value(start, interest_rate, years, n=1):
    return start * (1 + interest_rate / n) ** (n * years)


# Calculate investment value when taxes are paid at the end
def investment_value_end_tax(start, interest_rate, tax_rate,
                             deposit, years):
    balance = start
    total_interest_earned = 0

    for _ in range(years):
        interest_earned = balance * interest_rate
        total_interest_earned += interest_earned
        balance += interest_earned
        balance += deposit

    taxes = total_interest_earned * tax_rate
    balance -= taxes

    return balance


if __name__ == "__main__":

    # Original lab examples
    print("Investment examples:")
    print(f"{investment_value(1000, 0.05, 0, 0, 10):.2f}")
    print(f"{investment_value(1000, 0.05, 0, 100, 10):.2f}")
    print(f"{investment_value(10000, 0.13, 0.25, 1000, 30):.2f}")
    print(f"{investment_value(1, 1, 0, 0, 20):.2f}")

    # Experiment with different interest rates
    print("\nInterest rate experiments:")
    print(f"{investment_value(1000, 0.03, 0, 0, 20):.2f}")
    print(f"{investment_value(1000, 0.07, 0, 0, 30):.2f}")
    print(f"{investment_value(500000, -0.075, 0, 0, 10):.2f}")

    # Test investment goals
    print("\nYears to reach goals:")
    print(years_to_reach_goal(1000, 0.05, 0, 100, 2000))
    print(years_to_reach_goal(1000, 0.07, 0, 500, 10000))
    print(years_to_reach_goal(10000, 0.05, 0, 1000, 50000))

    # Compare annual taxes and taxes at the end
    print("\nTax comparison:")
    print(f"Annual taxes: {investment_value(10000, 0.13, 0.25, 1000, 30):.2f}")
    print(f"End taxes: {investment_value_end_tax(10000, 0.13, 0.25, 1000, 30):.2f}")

    # Compare regular and fast investment functions
    print("\nRegular versus fast calculation:")
    print(f"{investment_value(1000, 0.05, 0, 0, 10):.2f}")
    print(f"{fast_investment_value(1000, 0.05, 10):.2f}")

    # Experiment with compounding frequencies
    print("\nCompounding frequency experiments:")

    for n in [1, 2, 4, 12, 365, 31536000,
              0.0001, -1, -0.08, -0.05000001, -0.04]:

        result = fast_investment_value(1000, 0.5, 10, n)
        print(f"n = {n}: {result:,.2f}")
