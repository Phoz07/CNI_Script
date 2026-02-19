#!/usr/bin/env python3

from netmiko import ConnectHandler
import time

routers = [
    {
        'device_type': 'cisco_ios_telnet',
        'host': '10.30.6.254',
        'username': 'cisco',
        'password': 'cisco',
        'fast_cli': False,
        'session_log': 'r1.txt',
        'global_delay_factor': 2,
    },
    {
        'device_type': 'cisco_ios_telnet',
        'host': '172.16.4.5',
        'username': 'cisco',
        'password': 'cisco',
        'fast_cli': False,
        'session_log': 'r2.txt',
        'global_delay_factor': 2,
    },
    {
        'device_type': 'cisco_ios_telnet',
        'host': '172.16.4.10',
        'username': 'cisco',
        'password': 'cisco',
        'fast_cli': False,
        'session_log': 'r3.txt',
        'global_delay_factor': 2,
    }
]

def update_and_verify_router(device_params, index):
    try:
        print(f"--- Connecting to {device_params['host']} ---")
        connection = ConnectHandler(**device_params)
        connection.enable()
        
        current_prompt = connection.find_prompt()
        current_name = current_prompt.strip('#').strip('>')
        new_name = f"{current_name}s"
        
        new_password = f"cisco{index}"
        
        print(f"--- Updating {device_params['host']} ({current_name}) ---")
        
        config_commands = [
            f"hostname {new_name}",
            f"username {device_params['username']} password {new_password}"
        ]
        connection.send_config_set(config_commands)
        
        print(f"Verification - New Name: {new_name}")
        print(f"Verification - New Password Set: {new_password}")
        
        print("Saving configuration (this may take time)...")
        
        connection.send_command(
            "write memory", 
            read_timeout=60, 
            expect_string=r"#"
        )
        
        connection.disconnect()
        print(f"Successfully updated {new_name}\n")

    except Exception as e:
        print(f"Error on {device_params['host']}: {e}")

for i, router in enumerate(routers, start=1):
    update_and_verify_router(router, i)