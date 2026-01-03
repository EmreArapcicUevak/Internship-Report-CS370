from netmiko import (
    ConnectHandler,
    NetmikoTimeoutException,
    NetmikoAuthenticationException,
)
import sys, device_config

def main():
    # Netmiko device parameters (from your template)
    device = device_config.get_service_test_device()

    print(f"Connecting to {device['host']}...")
    try:
        # Establish connection
        connection = ConnectHandler(**device)
        print("Connection successful!")

        # Prompt for VLAN details (interactive - you can hardcode if preferred)
        vlan_number = input("Enter VLAN number (e.g., 100): ")
        vlan_name = input("Enter VLAN name (e.g., TestVLAN): ")

        # Commands to create the VLAN [1]
        # Explanation: 'vlan <number>' creates the VLAN, 'name <name>' assigns a name, 'exit' exits config mode.
        # Why these commands? Standard IOS way to create VLANs on Cisco devices like S300 [1].
        # How it works: send_config_set sends the list of commands in config mode and commits them.
        config_commands = [
            f'vlan {vlan_number}',
            f'name {vlan_name}',
            'exit'
        ]
        print("\nCreating VLAN...")
        output = connection.send_config_set(config_commands)
        print("\n----- Config Output -----")
        print(output)
        print("--------------------------")

        # Run 'show vlan' to verify the new VLAN
        print("\nRunning 'show vlan' to verify...")
        show_output = connection.send_command("show vlan")
        print("\n----- Show VLAN Output -----")
        print(show_output)
        print("--------------------------")

        # Disconnect
        connection.disconnect()
        print("\nDisconnected from device.")
    
    except NetmikoTimeoutException as e:
        # Specific handling for timeout errors (e.g., device not responding)
        print(f"\nConnection Timeout Error: {str(e)} - Check if the device is reachable or increase timeout.")
        sys.exit(1)

    except NetmikoAuthenticationException as e:
        # Specific handling for authentication errors (e.g., wrong username/password)
        print(f"\nAuthentication Error: {str(e)} - Check username, password, or secret.")
        sys.exit(1)

    except Exception as e:
        print(f"\nError: {str(e)}")
        sys.exit(1)
