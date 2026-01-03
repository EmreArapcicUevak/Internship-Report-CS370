from netmiko import ConnectHandler, NetmikoTimeoutException, NetmikoAuthenticationException
from .parsers import show_run_parser

def show_run(connection):
    output = connection.send_command("show run")
    parsed_output = show_run_parser.parse_running_config(output)

    return parsed_output