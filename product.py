

from abc import ABC, abstractmethod


class Product(ABC):
    # Define product behaviour (methods)

    @abstractmethod
    def get_name(self) -> str:
        """Equivalent to: public String getName() throws RemoteException"""

    @abstractmethod
    def get_description(self) -> str:
        """Equivalent to: public String getDescription() throws RemoteException"""

    @abstractmethod
    def get_price(self) -> float:
        """Equivalent to: public double getPrice() throws RemoteException"""
