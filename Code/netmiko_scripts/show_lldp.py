from netmiko import ConnectHandler, NetmikoTimeoutException, NetmikoAuthenticationException
from .parsers import show_lldp_parser

def show_lldp(connection):
    output = connection.send_command("show lldp neighbors")
    parsed_output = show_lldp_parser.parse_lldp(output)
    return parsed_output