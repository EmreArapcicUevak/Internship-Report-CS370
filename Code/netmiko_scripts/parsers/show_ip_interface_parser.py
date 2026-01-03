import re

from typing import List, Dict, Optional

def parse_ip_intrafece(output: str) -> Optional[List[Dict[str, str]]]:

  pattern = re.compile(
      r"^(\d{1,3}\.\d{1,3}\.\d{1,3}\.\d{1,3}/\d{1,2})\s+(\w*?\s\d+?)\s+([^\s\n]+)",
      re.MULTILINE
  )

  matches = pattern.findall(output)

  results = []

  for ip, interface, status in matches:
      results.append({
          "ip": ip,
          "interface": interface.strip(),
          "status": status.strip()
      })

  return results
