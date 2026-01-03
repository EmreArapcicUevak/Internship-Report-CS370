from netmiko import ConnectHandler, NetmikoTimeoutException, NetmikoAuthenticationException
from .parsers import show_cdp_neighbors_parser

def show_cdp(connection):
        output = connection.send_command("show cdp neighbors detail")
        parsed_output = show_cdp_neighbors_parser.parse_cdp_neighbors(output)
        return parsed_output