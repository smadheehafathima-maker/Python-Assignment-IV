
# ATM Transaction Handling

class InsufficientBalanceError(Exception):
    pass

balance = 5000

try:
    print("Initial Balance:", balance)
    amount = float(input("Enter withdrawal amount: "))

    if amount <= 0:
        raise ValueError("Enter a valid amount")

    if amount > balance:
        raise InsufficientBalanceError("Insufficient Balance")

    balance -= amount
    print("Withdrawal Successful!")
    print("Remaining Balance:", balance)

except ValueError as e:
    print("Invalid Input:", e)

except InsufficientBalanceError as e:
    print("Transaction Failed:", e)

finally:
    print("Thank you for using our ATM!")
