"""This module defines the ServiceChargeStrategy class."""

__author__ = "David Wells"
__version__ = "1.0.0"

from abc import ABC, abstractmethod
from bank_account import *

class ServiceChargeStrategy(ABC):
    BASE_SERVICE_CHARGE =  0.50
    
    @abstractmethod
    def calculate_service_charges(account: BankAccount) -> float:
        """
        Calculates service charges for a transaction.

        Args:
            account (BankAccount): The account affiliated with the transaction.

        Returns:
            float: The Service charge amount.
        """
        pass
