from datetime import date, timedelta
from bank_account.bank_account import BankAccount
from patterns.strategy import ManagementFeeStrategy

__author__ = "David Wells"
__Version__ = "1.0.0"

class InvestmentAccount(BankAccount):
    """
    InvestmentAccount class: Maintains Investment Account data
    """

    TEN_YEARS_AGO = date.today() - timedelta(days = 10 * 365.25)

    def __init__(self, account_number: int | None, client_number: int | None, balance: float | None, date_created: date, management_fee: float):
        """
        Initializes the class attributes with argument values

        Args:
            account_number (int): The clients account_number.
            client_number (int): The clients id number.
            balance (float): The clients bank balance.
            date_created(date): The date the account was created.
            management_fee(float): The flat rate fee for investment accounts.

        Raises:
            ValueError: When account_number or client_number is not of type int.
                or balance/BASE_SERVICE_CHARGE not of type float.
        """
        super().__init__(account_number, client_number, balance, date_created)

        if type(management_fee) is float:
            self.__management_fee = management_fee
        else:
            self.__management_fee = 2.55

        self._strategy = ManagementFeeStrategy(date_created, management_fee)

    def get_service_charges(self):
        """
        Function to get applicable service charges for Investment account.

        Returns:
            float: The accounts service charge.
        """
        return self._strategy.calculate_service_charges(self)
    
    def __str__(self):
        """
        Returns the string representation of the investment account.

        Returns:
            str: InvestmentAccount info formatted as a string.
        """
        if self._date_created >= self.TEN_YEARS_AGO:
            fee = f"${self.__management_fee:,.2f}"
        else:
            fee = "Waived"
        return (f"Account Number: {self.get_account_number} "
                + f"Balance: ${self.get_balance:,.2f}\n"
                + f"Date Created: {self._date_created} "
                + f"Management Fee: {fee} "
                + "Account Type: Investment")
