"""
client.py
Equivalent to Client.java.

Java RMI  ->  Pyro5
- LocateRegistry.getRegistry(host, port) -> Pyro5.api.locate_ns(host, port)
- (Product) registry.lookup("laptop")    -> Pyro5.api.Proxy(ns.lookup("laptop"))
"""

import Pyro5.api

from product import Product

HOST = "127.0.0.1"
REGISTRY_PORT = 9000


def main():
    try:
        # Get the registry (Pyro5 name server = Java rmiregistry)
        ns = Pyro5.api.locate_ns(host=HOST, port=REGISTRY_PORT)

        # Look up the laptop object and assign it to the laptop variable
        laptop: Product = Pyro5.api.Proxy(ns.lookup("laptop"))

        laptop_name = laptop.get_name()
        laptop_description = laptop.get_description()
        price = laptop.get_price()

        print("Name:" + laptop_name)
        print("Description: " + laptop_description)
        print("Price: " + str(price))

    except Exception as e:
        print("Exception in client side", e)


if __name__ == "__main__":
    main()
