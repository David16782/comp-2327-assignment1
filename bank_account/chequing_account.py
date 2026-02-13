from datetime import date
from bank_account.bank_account import BankAccount

__author__ = "David Wells"
__Version__ = "1.0.0"

class ChequingAccount(BankAccount):
    """
    ChequingAccount class: Maintains Chequing Account data
    """
    def __init__(self, account_number: int | None, client_number: int | None, balance: float | None, date_created: date, overdraft_limit: float, overdraft_rate: float, BASE_SERVICE_CHARGE: float):
        """
        Initializes the class attributes with argument values

        Args:
            BASE_SERVICE_CHARGE (float): The base service charge default value of 0.50.
            account_number (int): The clients account_number.
            client_number (int): The clients id number.
            balance (float): The clients bank balance.
            date_created(date): The date the account was created.
            overdraft_limit(float): The maximum overdraft amount before fees.
            overdraft_rate(float): The interest rate of the overdraft.

        Raises:
            ValueError: When account_number or client_number is not of type int.
                or balance/BASE_SERVICE_CHARGE not of type float.
        """
        super().__init__(account_number, client_number, balance, date_created, BASE_SERVICE_CHARGE)

        try:
            self.__overdraft_limit = float(overdraft_limit)
        except:
            self.__overdraft_limit = -100.0

        try:
            self.__overdraft_rate = float(overdraft_rate)
        except:
            self.__overdraft_rate = 0.05

    def get_service_charges(self) -> float:
        """
        Function to get applicable service charges for Chequing account.

        Returns:
            float: The accounts service charge.
        """

        if self.get_balance < self.__overdraft_limit:
            fee = self.BASE_SERVICE_CHARGE + (self.__overdraft_limit - self.get_balance) * self.__overdraft_rate
        else:
            fee = self.BASE_SERVICE_CHARGE
        return fee

    def __str__(self) -> str:
        """
        Returns the string representation of the chequing account

        Returns:
            str: ChequingAccount info formatted as a string
        """

        return (f"Account Number: {self.get_account_number} "
                + f"Balance: ${self.get_balance:,.2f}\n"
                +f"Overdraft Limit: ${self.__overdraft_limit:,.2f} "
                +f"Overdraft Rate: {self.__overdraft_rate*100}% "
                +"Account type: Chequing")