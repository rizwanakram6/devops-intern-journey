device_name = "Core_Switch_01"
ip_address = "192.168.1.1"

print(f"Connecting to {device_name} at {ip_address}...")


vlans = [10,20,30,99]
for vlan in vlans: 
	print(f"Creating VLAN {vlan}...")

