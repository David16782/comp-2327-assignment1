"""A program to demonstrate your understanding of the Observer Pattern.
"""

__author__ = "ACE Faculty"
__version__ = "1.0.0"
__credits__ = "<your name here>"

# 1.  Import all BankAccount types using the bank_account package
#     Import date
#     Import Client
from bank_account import*
from datetime import date
from client.client import Client

# 2. Create a Client object with data of your choice.
client = Client(1234, "david", "wells", "davidemail@email.com")

# 3a. Create a ChequingAccount object with data of your choice, using 
#   the client_number of the client created in step 2.
# 3b. Create a SavingsAccount object with data of your choice, using the
#   client_number of the client created in step 2.
chequing = ChequingAccount(12345, 1234, 1000.0, date.today(), 50, 0.10)
saving = SavingsAccount(123456, 1234, 1000.0, date.today(), 50.0)


# 4. The ChequingAccount and SavingsAccount objects are 'Subject' 
# objects. The Client object is an 'Observer' object.  
# 4a. Attach the Client object (created in step 1) to the 
#   ChequingAccount object (created in step 2).
# 4a. Attach the Client object (created in step 1) to the 
#   SavingsAccount object (created in step 2).

chequing.attach(client)
saving.attach(client)

# 5a. Create a second Client object with data of your choice.
# 5b. Create a SavingsAccount object with data of your choice, using the
#   client_number of the client created in this step.
client2 = Client (9876, "not", "david", "notdavidemail@email.com")
saving2 = SavingsAccount(1234567, 9876, 200000.0, date.today(), 100.0)
saving2.attach(client2)

# 6. Use the ChequingAccount and SavingsAccount objects created 
# in steps 3 and 5 above to perform transactions (deposits and 
# withdraws) which would cause the Subject (BankAccount) to notify the 
# Observer (Client) as well as transactions that would not 
# cause the Subject to notify the Observer.  Ensure each 
# BankAccount object performs at least 3 transactions.
# REMINDER: the deposit() and withdraw() methods can raise exceptions
# ensure the methods are invoked using proper exception handling such 
# that any exception messages are printed to the console.

chequing.deposit(100)
chequing.withdraw(1060)
chequing.deposit(100000)

saving.deposit(100000)
saving.withdraw(99999)
saving.withdraw(960)

saving2.withdraw(150000)
saving2.deposit(100)
saving2.withdraw(100)
