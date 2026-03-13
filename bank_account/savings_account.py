from datetime import date
from bank_account.bank_account import BankAccount
from patterns.strategy import MinimumBalanceStrategy

__author__ = "David Wells"
__Version__ = "1.0.0"

class SavingsAccount(BankAccount):
    """
    SavingsAccount class: Maintains Savings Account data
    """

    SERVICE_CHARGE_PREMIUM = 2.0

    def __init__(self, account_number: int | None, client_number: int | None, balance: float | None, date_created: date, minimum_balance: float):
        """
        Initializes the class attributes with argument values

        Args:
            account_number (int): The clients account_number.
            client_number (int): The clients id number.
            balance (float): The clients bank balance.
            date_created(date): The date the account was created.
            minimum_balance(float): The minimum balance before incurring extra premiums.

        Raises:
            ValueError: When account_number or client_number is not of type int.
                or balance/BASE_SERVICE_CHARGE not of type float.
        """
        super().__init__(account_number, client_number, balance, date_created)

        if type(minimum_balance) is float:
            self.__minimum_balance = minimum_balance
        else:
            self.__minimum_balance = 50.0
        self._strategy = MinimumBalanceStrategy(minimum_balance)

    def get_service_charges(self):
        """
        Function to get applicable service charges for Savings account.

        Returns:
            float: The accounts service charge.
        """
        return self._strategy.calculate_service_charges(self)
    
    def __str__(self):
        """
        Returns the string representation of the savings account.

        Returns:
            str: SavingsAccount info formatted as a string.
        """

        return (f"Account Number: {self.get_account_number} "
                + f"Balance: ${self.get_balance:,.2f}\n"
                + f"Minimum Balance: ${self.__minimum_balance:,.2f} "
                + "Account Type: Savings")
