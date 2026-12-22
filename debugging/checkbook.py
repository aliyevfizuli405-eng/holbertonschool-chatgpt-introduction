#!/usr/bin/python3
import math


class Checkbook:
    """Manage a checkbook with deposits, withdrawals and balance inquiries."""

    def __init__(self):
        """Initialize the checkbook with a zero balance."""
        self.balance = 0.0

    def deposit(self, amount):
        """Add the specified amount to the balance."""
        self.balance += amount
        print("Deposited ${:.2f}".format(amount))
        print("Current Balance: ${:.2f}".format(self.balance))

    def withdraw(self, amount):
        """Withdraw the specified amount if sufficient funds exist."""
        if amount > self.balance:
            print("Insufficient funds to complete the withdrawal.")
        else:
            self.balance -= amount
            print("Withdrew ${:.2f}".format(amount))
            print("Current Balance: ${:.2f}".format(self.balance))

    def get_balance(self):
        """Display the current balance."""
        print("Current Balance: ${:.2f}".format(self.balance))


def main():
    """Run the checkbook program and handle user input."""
    cb = Checkbook()

    while True:
        action = input(
            "What would you like to do? (deposit, withdraw, balance, exit): "
        ).strip().lower()

        if action == 'exit':
            break

        elif action in ('deposit', 'withdraw'):
            try:
                amount = float(input(
                    f"Enter the amount to {action}: $"
                ))

                if not math.isfinite(amount) or amount <= 0:
                    print("Please enter a valid positive amount.")
                    continue

                if action == 'deposit':
                    cb.deposit(amount)
                else:
                    cb.withdraw(amount)

            except ValueError:
                print("Invalid input. Please enter a valid number.")

        elif action == 'balance':
            cb.get_balance()

        else:
            print("Invalid command. Please try again.")


if __name__ == "__main__":
    main()