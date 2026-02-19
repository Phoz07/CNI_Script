#!/usr/bin/env python3

from netmiko import ConnectHandler
import json

routers = [
    {
        'device_type': 'cisco_ios_telnet',
        'host': '10.30.6.254',
        'username': 'admin',
        'password': 'cisco',
        'fast_cli': False,
        'session_log': 'debug_r1.txt',
    },
    {
        'device_type': 'cisco_ios_telnet',
        'host': '172.16.4.5',
        'username': 'admin',
        'password': 'cisco',
        'fast_cli': False,
        'session_log': 'debug_r2.txt',
        'global_delay_factor': 10,
    },
    {
        'device_type': 'cisco_ios_telnet',
        'host': '172.16.4.10',
        'username': 'admin',
        'password': 'cisco',
    }
]

def collect_router_data(device_params):
    try:
        connection = ConnectHandler(**device_params)
        connection.enable()
        
        print(f"--- Collecting data from {device_params['host']} ---")
        
        router_name = connection.send_command("show run | include hostname", read_timeout=60)
        spec = connection.send_command("show version", read_timeout=60)
        interfaces = connection.send_command("show ip interface brief", read_timeout=60)
        routing_table = connection.send_command("show ip route", read_timeout=60)
        
        print(f"Name: {router_name}")
        print(f"Specification:\n{spec}")
        print(f"Interfaces:\n{interfaces}")
        print(f"Routing Table:\n{routing_table}")
        print("-" * 40)
        
        connection.disconnect()
        
    except Exception as e:
        print(f"Failed to connect to {device_params['host']}: {e}")

for router in routers:
    collect_router_data(router)