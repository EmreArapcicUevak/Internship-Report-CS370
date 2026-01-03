import re

from typing import List, Dict, Optional

def parse_cdp_neighbors(output: str) -> Optional[List[Dict[str, str]]]:
  """
  Parses a CLI-style IP address table and extracts IP address, interface, and status
  from each row.

  The function expects each valid row to begin with an IP address in CIDR format,
  followed by an interface name, and then a one-word status (e.g., 'Valid', 'Not').

  Args:
      output (str): The raw multiline string output from a CLI command.

  Returns:
      List[Dict[str, str]]: A list of dictionaries where each dictionary contains:
          - 'ip': the IP address in CIDR format
          - 'interface': the interface name (e.g., 'vlan 1')
          - 'status': the status string (e.g., 'Valid' or 'Not')
  """

  pattern = re.compile(
      r"^Platform:\s+([^\n]+)\n.*\nInterface:\s+([^\s,]+),\s+Port ID\s+\(outgoing port\):\s+([^\n]+).*\n.*\nVersion:\s+([^\n]+)\n.*\n.*\n.*\nSysName:\s+([^\n]+)\nAddresses:\n\s+IP\s+([^\n]+)\n\s+IPv6\s([^\s]+)",
      re.MULTILINE
  )

  matches = pattern.findall(output)

  if not matches:
     return None
  results = []

  for platform, interface, portID, version, sysName, ipv4, ipv6 in matches:
      results.append({
          "platform": platform,
          "IPv4": ipv4.strip(),
          "IPv6": ipv6.strip(),
          "sysName": sysName.strip(),
          "version": version.strip(),
          "local-interface": interface.strip(),
          "neighbor-interface": portID.strip()
      })

  return results