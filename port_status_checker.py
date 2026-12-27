"""
Port Status Checker
Checks TCP connection availability on a host you own or are authorized to test.
"""
import socket


def parse_ports(port_input):
    """Accept one port or a range, with a maximum of 100 ports."""
    value = port_input.strip()
    try:
        if "-" in value:
            parts = value.split("-")
            if len(parts) != 2:
                raise ValueError
            start, end = (int(part.strip()) for part in parts)
            if start > end:
                raise ValueError("The first port must not exceed the last port.")
            ports = list(range(start, end + 1))
        else:
            ports = [int(value)]
    except ValueError as error:
        if str(error):
            raise
        raise ValueError("Enter a port such as 8000 or a range such as 20-25.")

    if any(port < 1 or port > 65535 for port in ports):
        raise ValueError("Ports must be between 1 and 65535.")
    if len(ports) > 100:
        raise ValueError("You can check a maximum of 100 ports at a time.")
    return ports


def check_port(host, port):
    """Return True if a TCP connection succeeds; otherwise return False."""
    with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as tcp_socket:
        tcp_socket.settimeout(1)
        result = tcp_socket.connect_ex((host, port))
        return result == 0


def main():
    print("=== TCP Port Status Checker ===")
    print("Only test your own computer, scanme.nmap.org, or systems you have permission to test.")
    host = input("Enter host (example: 127.0.0.1): ").strip()

    if not host:
        print("Error: Host name or IP address cannot be empty.")
        return

    try:
        resolved_host = socket.gethostbyname(host)
    except socket.gaierror:
        print(f"Error: Could not resolve host '{host}'. Check the spelling or network connection.")
        return

    port_input = input("Enter a port or range (example: 8000 or 20-25): ")
    try:
        ports = parse_ports(port_input)
    except ValueError as error:
        print(f"Error: {error}")
        return

    print(f"\nChecking {host} ({resolved_host})...")
    for port in ports:
        try:
            status = "Open" if check_port(resolved_host, port) else "Closed"
            print(f"Port {port}: {status}")
        except OSError as error:
            print(f"Port {port}: Could not check ({error})")


if __name__ == "__main__":
    main()
