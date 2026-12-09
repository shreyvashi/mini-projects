class InvalidAmountError(Exception):
    pass

class InsufficientBalanceError(Exception):
    pass


try:
    account_balance = int(input("Enter your Account balance: "))

    withdrawal_amount = int(input("Enter your withdrawal amount: "))

    if (withdrawal_amount < 0):
        raise InvalidAmountError("Withdrawal amount cannot be negative.")

    if (withdrawal_amount > account_balance):
        raise InsufficientBalanceError("Insufficient balance!")
    
except ValueError:
    print("Please enter a valid number.")

except InvalidAmountError as e:
    print(e)

except InsufficientBalanceError as e:
    print(e)
else:
    Remaining_Balance = account_balance - withdrawal_amount
    print("Withdrawal successfull")
    print(f"Remaining Balance: {Remaining_Balance}")
