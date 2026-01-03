import re

def parse_lldp(output: str):
  """
  Parses LLDP neighbor CLI output and extracts relevant neighbor information.

  Args:
    output (str): The raw multiline string output from a CLI command.

  Returns:
    Optional[List[Dict[str, str]]]: A list of dictionaries where each dictionary contains:
      - 'device name'
      - 'Device ID'
      - local port
      - neighbor port
  """

  pattern = r"(?P<local_port>\S+)\s+(?P<device_id>(?:[0-9a-f]{2}:){5}[0-9a-f]{2})\s+(?P<neighbor_port>\S+)\s+(?P<device_name>\S+)\s+(?P<capabilities>[A-Z,\s]+)\s+(?P<ttl>\d+)"
  return [m.groupdict() for m in re.finditer(pattern, output)]
