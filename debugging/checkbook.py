#!/usr/bin/python3
import math


class Checkbook:
    def __init__(self):
        self.balance = 0.0

    def deposit(self, amount):
        self.balance += amount
        print("Deposited ${:.2f}".format(amount))
        print("Current Balance: ${:.2f}".format(self.balance))

    def withdraw(self, amount):
        if amount > self.balance:
            print("Insufficient funds to complete the withdrawal.")
        else:
            self.balance -= amount
            print("Withdrew ${:.2f}".format(amount))
            print("Current Balance: ${:.2f}".format(self.balance))

    def get_balance(self):
        print("Current Balance: ${:.2f}".format(self.balance))

def read_amount(prompt):
    """Ask for an amount; return None if it is not a valid positive number."""
    try:
        amount = float(input(prompt))
    except ValueError:
        print("Invalid amount. Please enter a number.")
        return None
    if not math.isfinite(amount) or amount <= 0:
        print("Invalid amount. Please enter a number greater than 0.")
        return None
    return amount

def main():
    cb = Checkbook()
    while True:
        action = input("What would you like to do? (deposit, withdraw, balance, exit): ")
        if action.lower() == 'exit':
            break
        elif action.lower() == 'deposit':
            amount = read_amount("Enter the amount to deposit: $")
            if amount is not None:
                cb.deposit(amount)
        elif action.lower() == 'withdraw':
            amount = read_amount("Enter the amount to withdraw: $")
            if amount is not None:
                cb.withdraw(amount)
        elif action.lower() == 'balance':
            cb.get_balance()
        else:
            print("Invalid command. Please try again.")

if __name__ == "__main__":
    main()
