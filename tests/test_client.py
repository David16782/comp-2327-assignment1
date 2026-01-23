"""Unit testing for the Client class.

Usage: 

To execute all tests in the terminal execute the following command:
    python -m unittest tests/test_client.py
"""

__author__ = "David Wells"
__version__ = "1.0.0"

import unittest
from client.client import Client
from email_validator import validate_email, EmailNotValidError

class TestClient(unittest.TestCase):
    def test_init_valid(self):
        #Arrange & Act
        client = Client(1234, "David", "Wells", "myemail@gmail.com")

        #Assert
        self.assertEqual(1234, client._Client__client_number)
        self.assertEqual("David", client._Client__first_name)
        self.assertEqual("Wells", client._Client__last_name)
        self.assertEqual("myemail@gmail.com", client._Client__email_address)
    
    def test_init_invalid_client_number_raises_exception(self):
        #Arrange, Act and Assert
        with self.assertRaises(ValueError):
            Client("Not an int", "David", "Wells", "myemail@gmail.com")

    def test_init_invalid_first_name_raises_exception(self):
        #Arrange, Act and Assert
        with self.assertRaises(ValueError):
            Client(1234, "", "Wells", "myemail@gmail.com")

    def test_init_invalid_client_number_raises_exception(self):
        #Arrange, Act and Assert
        with self.assertRaises(ValueError):
            Client(1234, "David", "", "myemail@gmail.com")

    def test_init_invalid_client_number_raises_exception(self):
        #Arrange, Act and Assert
        with self.assertRaises(EmailNotValidError):
            Client(1234, "David", "Wells", "myemail")
    
    def setUp(self):
        self.client = Client(1234, "David", "Wells", "myemail@gmail.com")

    def test_client_number_accessor(self):
        # Act and Assert
        self.assertEqual(1234, self.client.get_client_number)

    def test_first_name_accessor(self):
        # Act and Assert
        self.assertEqual("David", self.client.get_first_name)

    def test_last_name_accessor(self):
        # Act and Assert
        self.assertEqual("Wells", self.client.get_last_name)

    def test_email_address_accessor(self):
        # Act and Assert
        self.assertEqual("myemail@gmail.com", self.client.get_email_address)

    def test_str_accessor(self):
        # Partial Arrange
        expected = f"Wells, David, [1234] - myemail@gmail.com\n"
        # Act and Assert
        self.assertEqual(expected, str(self.client))
