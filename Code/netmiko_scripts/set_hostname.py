from netmiko import ConnectHandler, NetmikoTimeoutException, NetmikoAuthenticationException

def main(connection, hostname : str):
    commands = [
        f"hostname {hostname}"
    ]
    output = connection.send_config_set(commands)
    return output
