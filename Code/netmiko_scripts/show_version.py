from netmiko import ConnectHandler, NetmikoTimeoutException, NetmikoAuthenticationException
from .parsers import show_version_parser

def show_version(connection):
    output = connection.send_command("show version")
    parsed_output = show_version_parser.parse_active_image_version(output)
    return parsed_output