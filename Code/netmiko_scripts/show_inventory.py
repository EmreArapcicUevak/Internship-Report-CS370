from netmiko import ConnectHandler, NetmikoTimeoutException, NetmikoAuthenticationException

def show_inventory(connection):
    output = connection.send_command("show inventory")
    return output
