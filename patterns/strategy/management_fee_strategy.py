"""This module defines the ManagementFeeStrategy class."""

__author__ = "David Wells"
__version__ = "1.0.0"

from bank_account import *
from .service_charge_strategy import ServiceChargeStrategy
from datetime import date, timedelta

class ManagementFeeStrategy(ServiceChargeStrategy):
    """Strategy for charging management fees."""
    TEN_YEARS_AGO = date.today() - timedelta(days = 10 * 365.25)
    
    def __init__ (self, date_created: date, management_fee: float):
        """
        Initializes an instance of the ManagementFeeStrategy class

        Args:
            date_created(date): The day the account was created.
            management_fee(float): The rate of fees being charged.
        """
        self._date_created = date_created
        self._management_fee = management_fee
    
    def calculate_service_charges(self, account):
        """
        Calculates service charges for a transaction.

        Args:
            account (BankAccount): The account affiliated with the transaction.

        Returns:
            float: The Service charge amount.
        """
        if self._date_created >= self.TEN_YEARS_AGO:
            charge = self.BASE_SERVICE_CHARGE + self.__management_fee
        else:
            charge = self.BASE_SERVICE_CHARGE
        return charge
