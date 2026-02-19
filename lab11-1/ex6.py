#!/usr/bin/env python3

from netmiko import ConnectHandler

r2 = {
    'device_type': 'cisco_ios_telnet',
    'host': '172.16.4.5',
    'username': 'cisco',
    'password': 'cisco2',
    'global_delay_factor': 2,
}

target_ip = "192.168.4.129"

source_lo1 = "192.168.4.1"     
source_lo2 = "192.168.4.65"    

next_hop_clockwise = "172.16.4.6"    
next_hop_counter_cw = "172.16.4.1"   

def apply_split_policy(device_params):
    try:
        print(f"--- Connecting to {device_params['host']} ---")
        connection = ConnectHandler(**device_params)
        connection.enable()
        
        print("Configuring Traffic Splitting Policy...")
        
        commands = [
            "no access-list 101", 
            "no access-list 102",
            "no route-map SPLIT_TRAFFIC",
            "no ip local policy route-map SPLIT_TRAFFIC",

            f"access-list 101 permit ip host {source_lo1} host {target_ip}",
            f"access-list 102 permit ip host {source_lo2} host {target_ip}",
            
            "route-map SPLIT_TRAFFIC permit 10",
            "match ip address 101",
            f"set ip next-hop {next_hop_clockwise}",
            "exit",

            "route-map SPLIT_TRAFFIC permit 20",
            "match ip address 102",
            f"set ip next-hop {next_hop_counter_cw}",
            "exit",
            
            "ip local policy route-map SPLIT_TRAFFIC"
        ]
        
        output = connection.send_config_set(commands)
        print("Configuration Applied.")
        
        print("\n--- Verifying Lo1 (Should go Clockwise via .6) ---")
        cmd1 = f"traceroute {target_ip} source {source_lo1} numeric"
        print(connection.send_command(cmd1, read_timeout=60))

        print("\n--- Verifying Lo2 (Should go Counter-Clockwise via .1) ---")
        cmd2 = f"traceroute {target_ip} source {source_lo2} numeric"
        print(connection.send_command(cmd2, read_timeout=60))
        
        connection.disconnect()

    except Exception as e:
        print(f"Error: {e}")

if __name__ == "__main__":
    apply_split_policy(r2)