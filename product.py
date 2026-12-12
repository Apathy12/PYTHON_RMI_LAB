"""
product.py
Equivalent to Product.java (the Remote Interface).

In Java, Product extends java.rmi.Remote and declares the methods a client
is allowed to call remotely. Python has no 'interface' keyword, so an
abstract base class (ABC) plays the same role: it defines the behaviour
every product must provide, without implementing it.
"""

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
