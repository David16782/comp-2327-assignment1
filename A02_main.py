"""A program to demonstrate the use of the BankAccount subclasses.
"""
__author__ = "ACE Faculty"
__version__ = "1.0.0"
__credits__ = ""

# 1.  Import all BankAccount types using the bank_account package
#     Import date from datetime

from bank_account import *
from datetime import date


# 2. Create an instance of a ChequingAccount with values of your 
# choice including a balance which is below the overdraft limit.
def main():
    chequing_account = ChequingAccount(1234, 12345, -1000.0, date.today(), -100.0, 0.05)

# 3. Print the ChequingAccount created in step 2.
    print(chequing_account.__str__())
# 3b. Print the service charges amount if calculated based on the 
# current state of the ChequingAccount created in step 2.
    print(chequing_account.get_service_charges())


# 4a. Use ChequingAccount instance created in step 2 to deposit 
# enough money into the chequing account to avoid overdraft fees.
    chequing_account.deposit(2000)
# 4b. Print the ChequingAccount
    print(chequing_account.__str__())
# 4c. Print the service charges amount if calculated based on the 
# current state of the ChequingAccount created in step 2.
    print(chequing_account.get_service_charges())


    print("===================================================")

# 5. Create an instance of a SavingsAccount with values of your 
# choice including a balance which is above the minimum balance.
    savings_account = SavingsAccount(1234, 12345, 1000.0, date.today(), 100.0)

# 6. Print the SavingsAccount created in step 5.
    print(savings_account.__str__())
# 6b. Print the service charges amount if calculated based on the 
# current state of the SavingsAccount created in step 5.
    print(savings_account.get_service_charges())


# 7a. Use this SavingsAccount instance created in step 5 to withdraw 
# enough money from the savings account to cause the balance to fall 
# below the minimum balance.
    savings_account.withdraw(990)
# 7b. Print the SavingsAccount.
    print(savings_account.__str__())
# 7c. Print the service charges amount if calculated based on the 
# current state of the SavingsAccount created in step 5.
    print(savings_account.get_service_charges())


    print("===================================================")

# 8. Create an instance of an InvestmentAccount with values of your 
# choice including a date created within the last 10 years.
    investment_account = InvestmentAccount(1234, 12345, 1000.0, date(2024, 2, 13), 2.55)

# 9a. Print the InvestmentAccount created in step 8.
    print(investment_account.__str__())
# 9b. Print the service charges amount if calculated based on the 
# current state of the InvestmentAccount created in step 8.
    print(investment_account.get_service_charges())

# 10. Create an instance of an InvestmentAccount with values of your 
# choice including a date created prior to 10 years ago.
    investment_account2 = InvestmentAccount(1234, 12345, 1000.0, date(2000, 2, 13), 2.55)
# 11a. Print the InvestmentAccount created in step 10.
    print(investment_account2.__str__())
# 11b. Print the service charges amount if calculated based on the 
# current state of the InvestmentAccount created in step 10.
    print(investment_account2.get_service_charges())


    print("===================================================")

# 12. Update the balance of each account created in steps 2, 5, 8 and 10 
# by using the withdraw method of the superclass and withdrawing 
# the service charges determined by each instance invoking the 
# polymorphic get_service_charges method.
    def update(account):
        charge = float(account.get_service_charges())
        account.withdraw(charge)

    update(chequing_account)
    update(savings_account)
    update(investment_account)
    update(investment_account2)

# 13. Print each of the bank account objects created in steps 2, 5, 8 and 10.
    print(chequing_account.__str__())
    print(savings_account.__str__())
    print(investment_account.__str__())
    print(investment_account2.__str__())

if __name__ == "__main__":
    main()