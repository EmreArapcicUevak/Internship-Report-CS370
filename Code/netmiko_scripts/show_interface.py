from netmiko import ConnectHandler, NetmikoTimeoutException, NetmikoAuthenticationException
import sys, device_config
from .parsers import show_ip_interface_parser

def show_interface(connection):
        output = connection.send_command("show ip interface")
        parsed_output = show_ip_interface_parser.parse_ip_interface(output)
        return parsed_output