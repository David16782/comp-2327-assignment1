"""This module defines the Observer class."""

__author__ = "David Wells"
__version__ = "1.0.0"

from abc import ABC, abstractmethod

class Observer(ABC):
    @abstractmethod
    def update(self, message: str) -> None:
        pass