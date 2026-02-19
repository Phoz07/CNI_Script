#!/usr/bin/env python3

from netmiko import ConnectHandler
import json

routers = [
    {
        'device_type': 'cisco_ios_telnet',
        'host': '10.30.6.254',
        'username': 'cisco',
        'password': 'cisco',
        'fast_cli': False,
        'session_log': 'debug_r1.txt',
    },
    {
        'device_type': 'cisco_ios_telnet',
        'host': '172.16.4.5',
        'username': 'cisco',
        'password': 'cisco',
        'fast_cli': False,
        'session_log': 'debug_r2.txt',
    },
    {
        'device_type': 'cisco_ios_telnet',
        'host': '172.16.4.10',
        'username': 'cisco',
        'password': 'cisco',
    }
]

def collect_router_data(device_params):
    try:
        connection = ConnectHandler(**device_params)
        connection.enable()
        
        print(f"--- Collecting data from {device_params['host']} ---")
        
        router_name = connection.send_command("show run | include hostname")
        spec = connection.send_command("show version")
        interfaces = connection.send_command("show ip interface brief")
        routing_table = connection.send_command("show ip route")
        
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