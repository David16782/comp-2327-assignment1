"""Unit testing for the BankAccount class.

Usage: 

To execute all tests in the terminal execute the following command:
    python -m unittest tests/test_bank_account.py
"""

__author__ = "David Wells"
__version__ = "1.0.0"

import unittest
from bank_account.bank_account import BankAccount

class TestBankAccount(unittest.TestCase):
    def test_init_valid(self):
        # Arrange & Act
        bank_account = BankAccount(1234, 12345, 1000.0)

        # Assert
        self.assertEqual(1234, bank_account._BankAccount__account_number)
        self.assertEqual(12345, bank_account._BankAccount__client_number)
        self.assertEqual(1000.0, bank_account._BankAccount__balance)
    
    def test_init_balance_invalid_unchanged(self):
        # Arrange & Act
        bank_account = BankAccount(1234, 12345, "sss")

        # Assert
        self.assertEqual(0, bank_account._BankAccount__balance)
    
    def test_init_invalid_account_number_raises_exception(self):
        # Arrange, Act and Assert
        with self.assertRaises(ValueError):
            BankAccount("not numeric", 12345, 1000.0)

    def test_init_invalid_client_number_raises_exception(self):
        # Arrange, Act and Assert
        with self.assertRaises(ValueError):
            BankAccount(1234, "not numeric", 1000.0)
    
    def setUp(self):
        self.bank_account = BankAccount(1234, 12345, 1000.0)
    
    def test_account_number_accessor(self):
        # Act and Assert
        self.assertEqual(1234, self.bank_account.get_account_number)

    def test_client_number_accessor(self):
        # Act and Assert
        self.assertEqual(12345, self.bank_account.get_client_number)
    
    def test_balance_accessor(self):
        # Act and Assert
        self.assertEqual(1000.0, self.bank_account.get_balance)
    
    def test_update_balance_positive(self):
        # Act
        self.bank_account.update_balance(100)

        # Assert
        self.assertEqual(1100.0, self.bank_account._BankAccount__balance)

    def test_update_balance_negative(self):
        # Act
        self.bank_account.update_balance(-100)
        
        # Assert
        self.assertEqual(900.0, self.bank_account._BankAccount__balance)

    def test_update_balance_positive(self):
        # Act
        self.bank_account.update_balance("not numeric")
        
        # Assert
        self.assertEqual(1000.0, self.bank_account._BankAccount__balance)
    
    def test_deposit_mutator(self):
        # Act
        self.bank_account.deposit(100)
        
        # Assert
        self.assertEqual(1100.0, self.bank_account._BankAccount__balance)
    
    def test_deposit_mutator_exception(self):
        # Act & Assert
        with self.assertRaises(ValueError):
            self.bank_account.deposit(-100)

    def test_withdraw_mutator(self):
        # Act
        self.bank_account.withdraw(100)
        
        # Assert
        self.assertEqual(900.0, self.bank_account._BankAccount__balance)

    def test_withdraw_mutator_exception(self):
        # Act & Assert
        with self.assertRaises(ValueError):
            self.bank_account.deposit(-100)

    def test_withdraw_mutator_exception(self):
        # Act & Assert
        with self.assertRaises(ValueError):
            self.bank_account.withdraw(2000)

    def test_str_accessor(self):
        # Partial Arrange
        expected = (f"Account Number: 1234 "
                + f"Balance: $1,000.00\n")
        # Act and Assert
        self.assertEqual(expected, str(self.bank_account))
