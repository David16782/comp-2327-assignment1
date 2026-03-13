__author__ = "David Wells"
__version__ = "1.0.0"

from email_validator import validate_email, EmailNotValidError
from utility.file_utils import simulate_send_email
from datetime import datetime

class Client:
    """
    Client class: Maintains client data
    """

    def __init__(self, client_number: int, first_name: str, last_name: str, email_address: str):
        """
        Initializes the class attributes with argument values

        Args:
            client_number (int): The clients id number.
            first_name (str): The clients first name.
            last_name (str): The clients last name.
            email_address (str): The clients email address.

        Raises:
            ValueError: When first_name is blank, last_name is blank.
            TypeError: When client_number is not of type int.
            EmailNotValidError: When email_address is not a valid email.
        """

        if isinstance(client_number, int):
            self.__client_number = client_number
        else:
            raise ValueError("client number must be of type int.")
        
        if len(first_name.strip()) > 0:
            self.__first_name = first_name
        else:
            raise ValueError("first name must not be blank")
        
        if len(last_name.strip()) > 0:
            self.__last_name = last_name
        else:
            raise ValueError("last name must not be blank")
        
        if validate_email(email_address):
            self.__email_address = email_address
        else:
            raise EmailNotValidError("Email must be a valid email")
        
    @property
    def get_client_number(self) -> int:
        """
        Accessor for client_number attribute

        Returns:
            int: Clients id number
        """

        return self.__client_number

    @property
    def get_first_name(self) -> str:
        """
        Accessor for first_name attribute

        Returns:
            str: Clients first name
        """
        return self.__first_name

    @property
    def get_last_name(self) -> str:
        """
        Accessor for last_name attribute

        Returns:
            str: Clients last name
        """

        return self.__last_name

    @property
    def get_email_address(self) -> str:
        """
        Accessor for email_address attribute

        Returns:
            str: Clients email address
        """

        return self.__email_address
    
    def update(self, message: str) -> None:
        """
        Function that sends an email alert when an event is triggered.

        Args: 
            message(str): The alert message received from the event.
        """
        subject = f"ALERT: Unusual Activity: {datetime.now()}"
        message = f"Notification for {self.__client_number}: {self.__first_name} {self.__last_name}: {message}"
        simulate_send_email(self.__email_address, subject, message)

    
    def __str__(self) -> str:
        """
        Returns the string representation of the client

        Returns:
            str: Client info formatted as a string
        """

        return (f"{self.__last_name}, "
                + f"{self.__first_name}, "
                + f"[{self.__client_number}] - "
                + f"{self.__email_address}\n")