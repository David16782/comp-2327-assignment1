"""Unit testing for the SavingsAccount class.

Usage: 

To execute all tests in the terminal execute the following command:
    python -m unittest tests/test_savings_account.py
"""

__author__ = "David Wells"
__version__ = "1.0.0"

import unittest
from bank_account.savings_account import SavingsAccount
from datetime import date

class TestSavingsAccount(unittest.TestCase):
    def test_init_valid(self):
        # Arrange & Act
        savings_account = SavingsAccount(1234, 12345, 1000.0, date.today(), 100.0)

        # Assert
        self.assertEqual(1234, savings_account._BankAccount__account_number)
        self.assertEqual(12345, savings_account._BankAccount__client_number)
        self.assertEqual(1000.0, savings_account._BankAccount__balance)
        self.assertEqual("2026-02-13", str(savings_account._date_created))
        self.assertEqual(100.0, savings_account._SavingsAccount__minimum_balance)
    
    def test_init_min_bal_invalid(self):
        # Arrange & Act
        savings_account = SavingsAccount(1234, 12345, 1000.0, date.today(), "111")

        # Assert
        self.assertEqual(50.0, savings_account._SavingsAccount__minimum_balance)

    def test_service_charge_greater(self):
        # Arrange & Act
        savings_account = SavingsAccount(1234, 12345, 1000.0, date.today(), 100.0)

        # Assert
        self.assertEqual(0.50, savings_account.get_service_charges())

    def test_service_charge_equal(self):
        # Arrange & Act
        savings_account = SavingsAccount(1234, 12345, 100.0, date.today(), 100.0)

        # Assert
        self.assertEqual(0.50, savings_account.get_service_charges())

    def test_service_charge_less(self):
        # Arrange & Act
        savings_account = SavingsAccount(1234, 12345, 50.0, date.today(), 100.0)

        # Assert
        self.assertEqual(1.0, savings_account.get_service_charges())
    
    def test_str_accessor(self):
        # Partial Arrange
        self.savings_account = SavingsAccount(1234, 12345, 1000.0, date.today(), 100.0)
        expected = (f"Account Number: 1234 "
                + f"Balance: $1,000.00\n"
                + f"Minimum Balance: $100.00 "
                + "Account Type: Savings")

        # Act and Assert
        self.assertEqual(expected, str(self.savings_account))