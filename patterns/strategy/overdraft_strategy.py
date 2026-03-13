"""This module defines the OverdraftStrategy class."""

__author__ = "David Wells"
__version__ = "1.0.0"

from bank_account import *
from .service_charge_strategy import ServiceChargeStrategy

class OverdraftStrategy(ServiceChargeStrategy):
    """Strategy for charging overdraft fees."""
    def __init__(self, overdraft_limit: float, overdraft_rate: float):
        """
        Initializes an instance of the OverdraftStrategy class

        Args:
            overdraft_limit(float): The amount of overdraft before fees.
            overdraft_rate(float): The rate of fees charged.
        """
        self._overdraft_limit = overdraft_limit
        self._overdraft_rate = overdraft_rate

        
    def calculate_service_charges(self, account):
        """
        Calculates service charges for a transaction.

        Args:
            account (BankAccount): The account affiliated with the transaction.

        Returns:
            float: The Service charge amount.
        """
        if account.get_balance < self._overdraft_limit:
            fee = self.BASE_SERVICE_CHARGE + (self._overdraft_limit - account.get_balance) * self._overdraft_rate
        else:
            fee = self.BASE_SERVICE_CHARGE
        return fee
        