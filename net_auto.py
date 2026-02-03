from netmiko import ConnectHandler
import getpass


def pull_config(ip_addr, username, password):
    cisco_device = {
        'device_type': 'cisco_ios',
        'host': ip_addr,
        'username': username,
        'password': password,
        'secret': password
    }


    try:
        print(f"\n--- Connecting to {ip_addr} ---")
        net_connect = ConnectHandler(**cisco_device)

        net_connect.enable()

        output = net_connect.send_command("show ip int brief")
        print(output)

        net_connect.disconnect()

    except Exception as error:
        print(f"Could not connect to {ip_addr}: {error}")


target_ip = input("Enter Switch IP: ")
user = input("Username: ")
pwd = getpass.getpass("Password: ")


pull_config(target_ip, user, pwd)
