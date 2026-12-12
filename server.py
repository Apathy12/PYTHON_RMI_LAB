"""
server.py
Equivalent to Server.java, ProductImpl.java, and ServerImpl.java.

Java RMI  ->  Pyro5
- ProductImpl implements Product        -> ProductImpl(Product) + @expose
- UnicastRemoteObject.exportObject(p)   -> daemon.register(p)
- LocateRegistry.getRegistry(host, port)-> Pyro5.api.locate_ns(host, port)
- registry.bind("laptop", stub)         -> ns.register("laptop", uri)

Note: ServerImpl.java is an empty file in the original Java project,
so its role is covered by this file.
"""

import Pyro5.api

from product import Product

HOST = "127.0.0.1"
REGISTRY_PORT = 9000


# ==========================================
# ProductImpl.java equivalent
# ==========================================
@Pyro5.api.expose  # Makes these methods callable by remote clients
class ProductImpl(Product):
    # Parametrized constructor
    def __init__(self, name: str, description: str, price: float):
        self.name = name
        self.description = description
        self.price = price

    def get_name(self) -> str:
        return self.name

    def get_description(self) -> str:
        return self.description

    def get_price(self) -> float:
        return self.price


# ==========================================
# Server.java equivalent
# ==========================================
def main():
    try:
        print("Server is booting....")

        # Create objects from ProductImpl and share them
        p1 = ProductImpl("Laptop", "Lenovo laptop", 800000.0)
        p2 = ProductImpl("Mobile", "MI 9 mobile", 24000.0)
        p3 = ProductImpl("Bag", "Branded bag", 800.0)
        p4 = ProductImpl("Charger", "MI Charger", 230.0)

        # The daemon "exports" objects so they can receive remote calls
        # (same job as UnicastRemoteObject.exportObject in Java)
        daemon = Pyro5.api.Daemon(host=HOST)

        # Get the registry (Pyro5 name server = Java rmiregistry)
        ns = Pyro5.api.locate_ns(host=HOST, port=REGISTRY_PORT)

        # Register the exported objects so the client can look them up by name
        # (same names as registry.bind(...) in Server.java)
        products = {"laptop": p1, "ram": p2, "bag": p3, "charger": p4}
        for name, product in products.items():
            uri = daemon.register(product)
            ns.register(name, uri)
            print(f"Bound '{name}' -> {uri}")

        print("Server is ready. Waiting for client requests...")
        daemon.requestLoop()

    except Exception as e:
        print("Server error", e)


if __name__ == "__main__":
    main()
