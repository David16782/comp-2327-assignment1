from datetime import date

__author__ = "David Wells"
__Version__ = "1.0.0"

class BankAccount:
    """
    BankAccount class: Maintains Bank Account data
    """

    def __init__(self, BASE_SERVICE_CHARGE: float = 0.50, account_number: int | None, client_number: int | None, balance: float | None, date_created: date):
        """
        Initializes the class attributes with argument values

        Args:
            BASE_SERVICE_CHARGE (float): The base service charge default value of 0.50.
            account_number (int): The clients account_number.
            client_number (int): The clients id number.
            balance (float): The clients bank balance.
            date_created(date): The date the account was created.

        Raises:
            ValueError: When account_number or client_number is not of type int.
                or balance/BASE_SERVICE_CHARGE not of type float.
        """

        if isinstance(BASE_SERVICE_CHARGE, float):
            self.__BASE_SERVICE_CHARGE = BASE_SERVICE_CHARGE
        else:
            raise ValueError("BASE_SERVICE_CHARGE must be of type float.")

        if isinstance(account_number, int | None):
            self.__account_number = account_number
        else:
            raise ValueError("Account number must be of type int.")
        
        if isinstance(client_number, int | None):
            self.__client_number = client_number
        else:
            raise ValueError("Client number must be of type int.")
        
        try:
            self.__balance = float(balance)
        except:
            self.__balance = 0
        
        if isinstance(date_created, date):
            self.date_created = date_created
        else:
            self.date_created = date.today()

    def get_service_charges(self) -> float:
        """
        Accessor for BASE_SERVICE_CHARGE attribute

        Returns:
            float: The accounts base service charge.
        """
        return self.__BASE_SERVICE_CHARGE
        
    @property
    def get_account_number(self) -> int:
        """
        Accessor for account_number attribute

        Returns:
            int: Clients account number
        """
        return self.__account_number

    @property
    def get_client_number(self) -> int:
        """
        Accessor for client_number attribute

        Returns:
            int: Clients client number
        """
        return self.__client_number

    @property
    def get_balance(self) -> float:
        """
        Accessor for balance attribute

        Returns:
            float: Clients account balance
        """
        return self.__balance
    
    def update_balance(self, amount: float) -> None:
        """
        Mutator method for balance

        Args:
            amount: Must be of type float
        
        Raises:
            ValueError: raises when amount is string but cannot be converted to float
            TypeError: raises when amount is not a string/numeric
        """
        try:
            amount = float(amount)
            self.__balance += amount
        except (ValueError, TypeError):
            self.__balance += 0


    def deposit(self, amount: float) -> None:
        """
        Mutator method for adding to balance attribute

        Args:
            amount: must be of type float and positive

        Raises:
            ValueError: raises when amount is non numeric or negative.
        """


        try:
            amount = float(amount)
        except (ValueError, TypeError):
            raise ValueError(f"Deposit amount: {amount} must be numeric.")
        
        if amount <= 0:
            formatted_amount = f"${amount:,.2f}"
            raise ValueError(f"Deposit amount: {formatted_amount} must be positive.")
        else:
            self.update_balance(amount)

    def withdraw(self, amount: float) -> None:
        """
        Mutator method for subtracting from balance attribute

        Args:
            amount: must be of type float and positive

        Raises:
            ValueError: raises when amount is non numeric or negative.
        """


        try:
            amount = float(amount)
        except (ValueError, TypeError):
            raise ValueError(f"Withdraw amount: {amount} must be numeric.")
        
        if amount <= 0:
            formatted_amount = f"${amount:,.2f}"
            raise ValueError(f"Withdraw amount: {formatted_amount} must be positive.")
        
        elif amount > self.get_balance:
            formatted_amount = f"${amount:,.2f}"
            formatted_balance = f"${self.get_balance:,.2f}"
            raise ValueError(f"Withdraw amount: {formatted_amount} must not exceed the account balance: {formatted_balance}.")
        else:
            self.update_balance(-amount)
    
    def __str__(self) -> str:
        """
        Returns the string representation of the bank account

        Returns:
            str: BankAccount info formatted as a string
        """

        return (f"Account Number: {self.__account_number} "
                + f"Balance: ${self.__balance:,.2f}\n")
