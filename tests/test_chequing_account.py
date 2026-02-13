"""Unit testing for the ChequingAccount class.

Usage: 

To execute all tests in the terminal execute the following command:
    python -m unittest tests/test_chequing_account.py
"""

__author__ = "David Wells"
__version__ = "1.0.0"

import unittest
from bank_account.chequing_account import ChequingAccount
from datetime import date

class TestBankAccount(unittest.TestCase):
    def test_init_valid(self):
        # Arrange & Act
        chequing_account = ChequingAccount(1234, 12345, 1000.0, date.today(), -100.0, 0.05, 0.05)

        # Assert
        self.assertEqual(0.05, chequing_account.BASE_SERVICE_CHARGE)
        self.assertEqual(1234, chequing_account._BankAccount__account_number)
        self.assertEqual(12345, chequing_account._BankAccount__client_number)
        self.assertEqual(1000.0, chequing_account._BankAccount__balance)
        self.assertEqual("2026-02-13", str(chequing_account._date_created))
        self.assertEqual(-100.0, chequing_account._ChequingAccount__overdraft_limit)
        self.assertEqual(0.05, chequing_account._ChequingAccount__overdraft_rate)

    def test_init_overdraft_limit_invalid(self):
        # Arrange & Act
        chequing_account = ChequingAccount(1234, 12345, 1000.0, date.today(), "not a float", 0.05, 0.05)

        # Assert
        self.assertEqual(-100.0, chequing_account._ChequingAccount__overdraft_limit)

    def test_init_overdraft_rate_invalid(self):
        # Arrange & Act
        chequing_account = ChequingAccount(1234, 12345, 1000.0, date.today(), -100.0, "not a float", 0.05)

        # Assert
        self.assertEqual(0.05, chequing_account._ChequingAccount__overdraft_rate)

    def test_init_date_invalid(self):
        # Arrange & Act
        chequing_account = ChequingAccount(1234, 12345, 1000.0, "its the date", -100.0, 0.05, 0.05)

        # Assert
        self.assertEqual("2026-02-13", str(chequing_account._date_created))

    def test_service_charge_balance_greater(self):
        # Arrange
        self.chequing_account = ChequingAccount(1234, 12345, 1000.0, date.today(), -100.0, 0.05, 0.05)
        # Act and Assert
        self.assertEqual(0.05, self.chequing_account.get_service_charges())

    def test_service_charge_balance_less(self):
        # Arrange
        self.chequing_account = ChequingAccount(1234, 12345, -400.0, date.today(), -100.0, 0.05, 0.05)
        # Act and Assert
        self.assertEqual(15.05, self.chequing_account.get_service_charges())

    def test_service_charge_balance_equal(self):
        # Arrange
        self.chequing_account = ChequingAccount(1234, 12345, -100.0, date.today(), -100.0, 0.05, 0.05)
        # Act and Assert
        self.assertEqual(0.05, self.chequing_account.get_service_charges())

    def test_str_accessor(self):
        # Partial Arrange
        self.chequing_account = ChequingAccount(1234, 12345, 1000.0, date.today(), -100.0, 0.05, 0.05)
        expected = (f"Account Number: 1234 "
                + f"Balance: $1,000.00\n"
                + f"Overdraft Limit: $-100.00 "
                + f"Overdraft Rate: 5.0% "
                + "Account type: Chequing")
        # Act and Assert
        self.assertEqual(expected, str(self.chequing_account))