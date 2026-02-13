"""Unit testing for the InvestmentAccount class.

Usage: 

To execute all tests in the terminal execute the following command:
    python -m unittest tests/test_investment_account.py
"""

__author__ = "David Wells"
__version__ = "1.0.0"

import unittest
from bank_account.investment_account import InvestmentAccount
from datetime import date, timedelta

TEN_YEARS_AGO = date.today() - timedelta(days = 10 * 365.25)

class TestInvestmentAccount(unittest.TestCase):
    def test_init_valid(self):
        # Arrange & Act
        investment_account = InvestmentAccount(1234, 12345, 1000.0, date.today(), 2.55)

        # Assert
        self.assertEqual(1234, investment_account._BankAccount__account_number)
        self.assertEqual(12345, investment_account._BankAccount__client_number)
        self.assertEqual(1000.0, investment_account._BankAccount__balance)
        self.assertEqual("2026-02-13", str(investment_account._date_created))
        self.assertEqual(2.55, investment_account._InvestmentAccount__management_fee)
    
    def test_init_fee_not_valid(self):
        # Arrange & Act
        investment_account = InvestmentAccount(1234, 12345, 1000.0, date.today(), "111")

        # Assert
        self.assertEqual(2.55, investment_account._InvestmentAccount__management_fee)

    def test_service_charge_more_than_10(self):
        # Arrange
        self.investment_account = InvestmentAccount(1234, 12345, 1000.0, date(2000, 2, 13), 2.55)

        # Act & Assert
        self.assertEqual(0.50, self.investment_account.get_service_charges())

    def test_service_charge_exactly_10(self):
        # Arrange
        self.investment_account = InvestmentAccount(1234, 12345, 1000.0, TEN_YEARS_AGO, 2.55)

        # Act & Assert
        self.assertEqual(3.05, self.investment_account.get_service_charges())

    def test_service_charge_within_10(self):
        # Arrange
        self.investment_account = InvestmentAccount(1234, 12345, 1000.0, date(2020, 2, 13), 2.55)

        # Act & Assert
        self.assertEqual(3.05, self.investment_account.get_service_charges())

    def test_str_accessor(self):
        # Partial Arrange
        self.investment_account = InvestmentAccount(1234, 12345, 1000.0, "2000-02-13", 2.55 )
        expected = (f"Account Number: 1234 "
                + f"Balance: $1,000.00\n"
                + f"Date Created: 2000-02-13 "
                + f"Management Fee: Waived"
                + "Account Type: Investment")
        # Act and Assert
        self.assertEqual(expected, str(self.investment_account))

    def test_str_accessor(self):
        # Partial Arrange
        self.investment_account = InvestmentAccount(1234, 12345, 1000.0, date.today(), 2.55 )
        expected = (f"Account Number: 1234 "
                + f"Balance: $1,000.00\n"
                + f"Date Created: 2026-02-13 "
                + f"Management Fee: $2.55 "
                + "Account Type: Investment")
        # Act and Assert
        self.assertEqual(expected, str(self.investment_account))