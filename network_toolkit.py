
import socket
import subprocess
import platform

def ip_lookup():
    domain = input("Enter website name: ")
    try:
        print("\nIP Address:", socket.gethostbyname(domain))
    except socket.gaierror:
        print("Unable to find IP address!")


def ping_test():
    domain = input("Enter website name: ")
    command = ["ping", "-n", "4", domain] if platform.system() == "Windows" else ["ping", "-c", "4", domain]

    try:
        subprocess.run(command, timeout=20)
    except subprocess.TimeoutExpired:
        print("Ping request timed out!")
    except FileNotFoundError:
        print("Ping command not found!")


def dns_lookup():
    domain = input("Enter domain name: ")
    try:
        results = socket.getaddrinfo(domain, None)
        addresses = set(item[4][0] for item in results)

        print("\nDNS Lookup Results:")
        for address in addresses:
            print("IP Address:", address)
    except socket.gaierror:
        print("DNS Lookup Failed!")


def traceroute():
    domain = input("Enter website name: ")

    print("\nTracing network route...\n")

    if platform.system() == "Windows":
        command = ["tracert", "-d", "-h", "15", "-w", "1000", domain]
    else:
        command = ["traceroute", "-m", "15", "-w", "1", domain]

    try:
        subprocess.run(command, timeout=30)
    except subprocess.TimeoutExpired:
        print("Traceroute timed out!")
    except FileNotFoundError:
        print("Traceroute command not found!")


def port_checker():
    host = input("Enter website name: ")

    try:
        ip = socket.gethostbyname(host)
        port = int(input("Enter port number: "))

        if not 1 <= port <= 65535:
            print("Invalid port number!")
            return

        client = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
        client.settimeout(3)

        result = client.connect_ex((ip, port))

        if result == 0:
            print("\nPort", port, "is OPEN")
        else:
            print("\nPort", port, "is CLOSED or FILTERED")

        client.close()

    except socket.gaierror:
        print("Invalid website name!")
    except ValueError:
        print("Enter a valid port number!")
    except OSError as error:
        print("Network error:", error)


def main_menu():
    while True:
        print("\n================================")
        print("   NETWORK DIAGNOSTICS TOOLKIT")
        print("================================")
        print("1. IP Lookup")
        print("2. Ping Test")
        print("3. DNS Lookup")
        print("4. Traceroute")
        print("5. Port Checker")
        print("6. Exit")

        choice = input("\nEnter your choice: ")

        if choice == "1":
            ip_lookup()
        elif choice == "2":
            ping_test()
        elif choice == "3":
            dns_lookup()
        elif choice == "4":
            traceroute()
        elif choice == "5":
            port_checker()
        elif choice == "6":
            print("Thank you for using Network Toolkit!")
            break
        else:
            print("Invalid choice!")


main_menu()
