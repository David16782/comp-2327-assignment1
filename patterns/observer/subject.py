"""This module defines the Subject class."""

__author__ = "David Wells"
__version__ = "1.0.0"

from abc import ABC, abstractmethod

class Subject(ABC):
    def __init__(self):
        self._observers = []

    @abstractmethod
    def attach(self, observer) -> None:
        pass

    @abstractmethod
    def detach(self, observer) -> None:
        pass

    @abstractmethod
    def notify(self, message: str) -> None:
        pass