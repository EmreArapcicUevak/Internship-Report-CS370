from netmiko import ConnectHandler, NetmikoTimeoutException, NetmikoAuthenticationException

def show_vlan(connection):
    output = connection.send_command("show vlan")
    return output