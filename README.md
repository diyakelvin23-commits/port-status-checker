# Port Status Checker

A beginner-friendly Python TCP port checker. It attempts a TCP connection to a host and port using Python's `socket` module, then reports whether the connection succeeded.

## Responsible use and permission

**Only use this tool on your own computer, on `scanme.nmap.org` in accordance with the Nmap project's practice-site terms, or on systems for which you have explicit permission to test. Never scan systems you do not own or have permission to test.**

This project is intended for small, educational checks. It is not a full network scanner.

## Features

- Checks one TCP port or a range of ports.
- Uses `socket.socket()` and `connect_ex()`.
- Sets a 1-second socket timeout.
- Prints `Open` when `connect_ex()` returns `0`; otherwise prints `Closed`.
- Handles host names that cannot be resolved with a clear error.
- Limits each run to a maximum of 100 ports.
- Validates port numbers (1–65535).

## Requirements

- Python 3.8 or later
- No third-party packages required

## How to run

1. Clone or download this repository.
2. Open a terminal in the project folder.
3. Run:

   ```bash
   python port_status_checker.py
   ```

   On some systems, use `python3` instead of `python`.

4. Enter an authorized host, such as `127.0.0.1`.
5. Enter one port (for example, `8000`) or a small range (for example, `20-25`).

## Test locally with a web server

This test checks only your own computer (`127.0.0.1`).

1. Open a terminal in a separate window.
2. Start a local web server:

   ```bash
   python -m http.server 8000
   ```

3. Leave that server running.
4. In another terminal, run the checker:

   ```bash
   python port_status_checker.py
   ```

5. Enter `127.0.0.1` as the host and `8000` as the port. It should report:

   ```text
   Port 8000: Open
   ```

6. Stop the web server by returning to its terminal and pressing `Ctrl + C`.
7. Run the checker again with host `127.0.0.1` and port `8000`. It should now report:

   ```text
   Port 8000: Closed
   ```

## Sample output

Example when the local server is running:

```text
=== TCP Port Status Checker ===
Only test your own computer, scanme.nmap.org, or systems you have permission to test.
Enter host (example: 127.0.0.1): 127.0.0.1
Enter a port or range (example: 8000 or 20-25): 8000

Checking 127.0.0.1 (127.0.0.1)...
Port 8000: Open
```

Example for an invalid host:

```text
Enter host (example: 127.0.0.1): host-name-that-does-not-exist.invalid
Error: Could not resolve host 'host-name-that-does-not-exist.invalid'. Check the spelling or network connection.
```

## Common TCP ports

| Port | Common use |
|---:|---|
| 22 | SSH – secure remote login and command-line access |
| 80 | HTTP – unencrypted web traffic |
| 443 | HTTPS – HTTP secured with TLS |

A port number alone does not prove which application or service is running. These are the ports commonly associated with those services.

## Important interpretation note

`Open` means a TCP connection to that port succeeded. `Closed` in this beginner tool means the connection did not succeed within the check. A firewall, filtering rule, network problem, or unavailable host can also prevent a connection, so `Closed` does not always prove that no service exists.

## Project structure

```text
port-status-checker/
├── port_status_checker.py
└── README.md
```

## Learning outcomes

This project introduces:

- TCP connection attempts
- Ports and common network services
- Python sockets and `connect_ex()`
- Socket timeouts
- Host name resolution and `socket.gaierror`
- Responsible, permission-based network testing
