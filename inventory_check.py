devices = [
	{"name": "Access_SW1", "ip":"192.168.1.10", "status" : "up"},
	{"name" : "Access_SW2", "ip" : "192.168.1.11", "status" : "down"},
	{"name" : "Core_R1" , "ip" : "192.168.1.1" , "status" : "up"},
	{"name" : "Core_R2", "ip" : "192.168.1.2", "status" : "down"},
]


print("-----Network Status-----")


for device in devices:
	if device["name"].startswith("Core"):
		print(f"{device['name']} ({device['ip']}) is active.")
	else:
		print(f"Alert: {device['name']} ({device['ip']}) is reachable! {device['name']}")

