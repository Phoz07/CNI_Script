#!/usr/bin/env python3

from netmiko import ConnectHandler
import time

r2 = {
    'device_type': 'cisco_ios_telnet',
    'host': '172.16.4.5',
    'username': 'admin',
    'password': 'cisco',
    'global_delay_factor': 2,
}

target_ip = "192.168.4.129"
target_ip2 = "192.168.2.129"


def get_trace_path(device_params, source_interface, target):
    try:
        print(f"--- Connecting to {device_params['host']} ---")
        connection = ConnectHandler(**device_params)
        connection.enable()
        
        cmd = f"traceroute {target} source {source_interface} numeric"
        
        print(f"Tracing {source_interface} -> {target}...")
        
        output = connection.send_command(cmd, read_timeout=120)

        connection.disconnect()
        return output

    except Exception as e:
        return f"Error: {e}"

print(f"\nPath: Lo1 -> Lo3 :")
path1 = get_trace_path(r2, "Loopback1", target_ip)
print(path1)

print(f"\nPath: Lo2 -> Lo3 :")
path2 = get_trace_path(r2, "Loopback2", target_ip)
print(path2)

print(f"\nPath: Lo1 -> Lo3(friend) :")
path1 = get_trace_path(r2, "Loopback2", target_ip2)
print(path1)

print(f"\nPath: Lo2 -> Lo3(friend) :")
path2 = get_trace_path(r2, "Loopback2", target_ip2)
print(path2)