""""A program written to demonstrate the use of the BankAccount and 
Client classes.
"""

from bank_account.bank_account import BankAccount
from client.client import Client

__author__ = "ACE Faculty"
__version__ = "1.0.0"
__credits__ = "David Wells"

def main():
    """The main function."""

    # 1
    try:
        client = Client(1234, "David", "Wells", "myemail@gmail.com")
    except ValueError as error:
        print(error)

    # 2
    try:
        bank_account = BankAccount(None, None, None)
    except ValueError as error:
        print(error)

    # 3
    try:
        bank_account = BankAccount(123, 1234, 1000.0)
    except ValueError as error:
        print(error)

    # 4
    try:
        bank_account2 = BankAccount(123, 1234, "non-float")
    except ValueError as error:
        print(error)

    # 5
    print(client.__str__())
    print(bank_account.__str__())

    # 6
    try:
        bank_account.deposit("not numeric")
    except ValueError as error:
        print(error)

    # 7
    try:
        bank_account.deposit(-100)
    except ValueError as error:
        print(error)

    # 8.
    try:
        bank_account.withdraw(100)
    except ValueError as error:
        print(error)

    # 9
    try:
        bank_account.withdraw("not numeric")
    except ValueError as error:
        print(error)

    # 10
    try:
        bank_account.withdraw(-100)
    except ValueError as error:
        print(error)


    # 11
    try:
        bank_account.withdraw(2000)
    except ValueError as error:
        print(error)

    # 12
    print(bank_account.__str__())

if __name__ == "__main__":
    main()
