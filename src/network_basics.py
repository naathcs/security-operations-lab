import ipaddress

def inspect_address(value):
    address = ipaddress.ip_address(value)
    return {
        "address": str(address),
        "version": address.version,
        "is_private": address.is_private,
        "is_loopback": address.is_loopback,
        "is_multicast": address.is_multicast,
    }

if __name__ == "__main__":
    for value in ("10.10.10.21", "198.51.100.24", "203.0.113.77", "127.0.0.1"):
        print(inspect_address(value))
