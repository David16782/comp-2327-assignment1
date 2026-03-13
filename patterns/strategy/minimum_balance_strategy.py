"""This module defines the MinimumBalanceStrategy class."""

__author__ = "David Wells"
__version__ = "1.0.0"

from bank_account import *
from .service_charge_strategy import ServiceChargeStrategy

class MinimumBalanceStrategy(ServiceChargeStrategy):
    """Strategy for charging minimum balance fees."""
    SERVICE_CHARGE_PREMIUM = 2.0

    def __init__ (self, minimum_balance: float):
        """
        Initializes an instance of the MinimumBalanceStrategy class

        Args:
            minimum_balance(float): The minimum balance before charging fees.
        """
        self._minimum_balance = minimum_balance
    
    def calculate_service_charges(self, account):
        """
        Calculates service charges for a transaction.

        Args:
            account (BankAccount): The account affiliated with the transaction.

        Returns:
            float: The Service charge amount.
        """
        if account.get_balance >= self._minimum_balance:
            charge = self.BASE_SERVICE_CHARGE
        else:
            charge = self.BASE_SERVICE_CHARGE * self.SERVICE_CHARGE_PREMIUM
        return charge