# Python RMI Lab: Java RMI to Pyro5

This project translates the Java RMI example in [nix1947/sunway_dpp/JAVA_RMI_IV](https://github.com/nix1947/sunway_dpp/tree/master/JAVA_RMI_IV) into Python using [Pyro5](https://pyro5.readthedocs.io/) (Python Remote Objects).

The server creates four `Product` objects and registers them by name in a registry. The client looks up the `laptop` product by name and calls its methods remotely.

## File mapping

| Python file | Java equivalent | Role |
| --- | --- | --- |
| `product.py` | `Product.java` | Remote interface (abstract base class with `get_name`, `get_description`, `get_price`) |
| `server.py` | `Server.java`, `ProductImpl.java`, `ServerImpl.java` | Implements `Product`, creates the objects, and registers them |
| `client.py` | `Client.java` | Looks up `laptop` and prints its details |

| Java RMI | Pyro5 |
| --- | --- |
| `rmiregistry 9000` | `python -m Pyro5.nameserver -n 127.0.0.1 -p 9000` |
| `extends Remote` interface | `ABC` with `@abstractmethod` |
| `UnicastRemoteObject.exportObject(obj, 0)` | `daemon.register(obj)` |
| `LocateRegistry.getRegistry("127.0.0.1", 9000)` | `Pyro5.api.locate_ns(host="127.0.0.1", port=9000)` |
| `registry.bind("laptop", stub)` | `ns.register("laptop", uri)` |
| `(Product) registry.lookup("laptop")` | `Pyro5.api.Proxy(ns.lookup("laptop"))` |

## Requirements

- Python 3.9 or newer
- Pyro5

```bash
pip install -r requirements.txt
```

## How to run

Open three terminals in the project folder and run one command in each, in this order.

**Terminal 1: start the registry (name server)**

```bash
python -m Pyro5.nameserver -n 127.0.0.1 -p 9000
```

The `-n 127.0.0.1` option makes the name server listen on the same IPv4 address the server and client connect to.

**Terminal 2: start the server**

```bash
python server.py
```

Expected output:

```text
Server is booting....
Bound 'laptop' -> PYRO:obj_...@127.0.0.1:...
Bound 'ram' -> PYRO:obj_...@127.0.0.1:...
Bound 'bag' -> PYRO:obj_...@127.0.0.1:...
Bound 'charger' -> PYRO:obj_...@127.0.0.1:...
Server is ready. Waiting for client requests...
```

**Terminal 3: run the client**

```bash
python client.py
```

Expected output:

```text
Name:Laptop
Description: Lenovo laptop
Price: 800000.0
```

Press `Ctrl+C` in Terminals 1 and 2 to stop the name server and the server.

## Notes

- The Mobile product is registered as `ram`, which matches the name used in the original `Server.java`.
- `ServerImpl.java` is an empty file in the original Java project, so `server.py` covers its role.
