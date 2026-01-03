import re

def parse_running_config(output : str):
  # Hostname
  hostname = re.search(r'hostname (\S+)', output)
  hostname = hostname.group(1) if hostname else 'Not found'

  # IP Address and Subnet on interface vlan 900
  ip_match = re.search(
      r'ip address\s+(?P<ip_address>\d{1,3}(?:\.\d{1,3}){3})\s+(?P<subnet_mask>\d{1,3}(?:\.\d{1,3}){3})',
      output, re.DOTALL | re.IGNORECASE)

  ip_address = ip_match.group('ip_address') if ip_match else 'Not found'
  subnet_mask = ip_match.group('subnet_mask') if ip_match else 'Not found'

  version_match = re.search(
    r'^v(?P<version>\d+(?:\.\d+){2,3})\b',
    output, re.IGNORECASE | re.MULTILINE
  )

  os_version = version_match.group("version") if version_match else 'Not found'

  vlan_matches = re.findall(r"^vlan ([\d,-]+)", output, re.MULTILINE)
  vlans = []

  for match in vlan_matches:
    items = match.split(',')
    vlans.extend(item.strip() for item in items)

  voice_vlan_id_match = re.search(r'^voice vlan id (?P<voice_vlan_ID>\d+)', output, re.MULTILINE)
  voice_vlan_id = voice_vlan_id_match.group("voice_vlan_ID") if voice_vlan_id_match else 'Not Found'

  voice_vlans = re.findall(r'^voice vlan oui-table add (.+)', output, re.MULTILINE)

  snmp_enabled = True if 'snmp-server server' in output else False
  
  snmp_server_com_match = re.search(r'snmp-server community\s(?P<snmp_server_com>\S+)', output)
  snmp_server_com = snmp_server_com_match.group("snmp_server_com") if snmp_server_com_match else "Not Found" if snmp_enabled else "Not Available"

  snmp_server_group_match = re.search(r'snmp-server group\s+(?P<snmp_server_group>.+)\n', output)
  snmp_server_group = snmp_server_group_match.group("snmp_server_group") if snmp_server_group_match else "Not Found" if snmp_enabled else "Not Available"

  interfaces = []
  for match in re.finditer(r'interface (?P<interface_name>[^\n]+)\n(?P<interface_settings>.*?)(?=^!|\Z)', output, flags=re.DOTALL | re.MULTILINE):
      name = match.group("interface_name").strip()
      
      # Split by newline and strip each line
      raw_settings = match.group("interface_settings").strip().splitlines()
      settings = [line.strip() for line in raw_settings if line.strip()]  # remove empty lines

      interfaces.append({
          "name": name,
          "settings": settings
      })

  return {
     "Hostname" : hostname,
     "IP Address" : ip_address,
     "Subnet Mask" : subnet_mask,
     "OS Version" : os_version,
     "Vlans" : vlans,
     "Voice Vlan ID" : voice_vlan_id,
     "Voice Vlans" : voice_vlans,
     "SNMP Enabled" : snmp_enabled,
     "SNMP Server Community" : snmp_server_com,
     "SNMP Server Group" : snmp_server_group,
     "Interfaces" : interfaces
  }
