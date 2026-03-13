# Intermediate Software Development Automated Teller Project

This project will be developed over the course of several assignments.  Each assignment will build on the work done in the previous assignment(s).  Ultimately, an entire system will be created to manage bank transactions for clients who have one or more bank accounts.

## Author

David Wells

## Assignment

Assignment 3: Assignment3 Patterns

## Encapsulation

Encapsulation is achieved by creating private attributes using double under scores. Private attributes cannot be accessed outside of the class without using name mangling or defined accessors/mutators.

## Polymorphism

Polymorphism is achieved by inheriting attributes from the BankAccount superclass and overriding the get_service_charges method.
    It allows me to do things like at the end of A02_main where I made an update function rather than individually calling separate methods to update each class separately with their own methods.

## Strategy Pattern

Strategy Patterns are used in this assignment to separate the logic of calculating fees away from the Account classes which should be just used for storing data. 
    This can be helpful in maintaining the code. For example if I wanted to change fee logic there is a section of code that just handles fee logic making it simpler to modify. Or if I wanted to make a new account type I can easily make another strategy very cleanly.

## Observer Pattern 
The observer pattern is used to send notifications to the clients.
    The bank account class acts as the subject and the client as the observer.

    When an event happens in this case the update_balance it will check if it meets any conditions laid out such as the large transaction or the low balance warning and if it does it will send a message to the subject which is the client class. 

    The client class then sends an email notification to the client.