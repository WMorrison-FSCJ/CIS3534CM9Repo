#!/usr/bin/env python3
"""
Name: Network Inventory Update Tool
Author: William Morrison
GPA: 6
Description:
    This program allows a user to update IP addresses for routers and switches.
    It validates device names and IP addresses, tracks invalid attempts,
    and summarizes updates.
"""

# ---------------------- CONSTANTS ----------------------
UPDATE_PROMPT = "\nWhich device would you like to update (enter x to quit)? "
NEW_IP_PROMPT = "What is the new IP address (format: 111.111.111.111)? "
SORRY_MSG = "Sorry, that is not a valid IP address\n"
QUIT_OPTION = "x"

# ---------------------- DATA ----------------------
routers = {
    "router1": "10.10.10.1",
    "router2": "20.20.20.1",
    "router3": "30.30.30.1"
}

switches = {
    "switch1": "10.10.10.2",
    "switch2": "10.10.10.3",
    "switch3": "10.10.10.4",
    "switch4": "10.10.10.5",
    "switch5": "20.20.20.2",
    "switch6": "20.20.20.3",
    "switch7": "30.30.30.2",
    "switch8": "30.30.30.3",
    "switch9": "30.30.30.4" 

}

# ---------------------- FUNCTIONS ----------------------
def display_inventory():
    """Displays current routers and switches."""
    print("\nNetwork Equipment Inventory")
    print("\tEquipment Name\tIP Address")

    for router, ip in routers.items():
        print(f"\t{router}\t\t{ip}")

    for switch, ip in switches.items():
        print(f"\t{switch}\t\t{ip}")


def validate_device(device):
    """Checks if device exists in routers or switches."""
    return device in routers or device in switches


def get_valid_ip(invalid_ip_list):
    """
    Prompts user for IP address and validates:
    - Must have 4 octets
    - Must be numeric only (no letters)
    - Each octet between 0–255
    """
    while True:
        ip_address = input(NEW_IP_PROMPT)

        # Check for letters
        if any(char.isalpha() for char in ip_address):
            print(SORRY_MSG)
            invalid_ip_list.append(ip_address)
            continue

        octets = ip_address.split('.')

        if len(octets) != 4:
            print(SORRY_MSG)
            invalid_ip_list.append(ip_address)
            continue

        valid = True
        for octet in octets:
            if not octet.isdigit():
                valid = False
                break

            value = int(octet)
            if value < 0 or value > 255:
                valid = False
                break

        if valid:
            return ip_address
        else:
            print(SORRY_MSG)
            invalid_ip_list.append(ip_address)


def update_device(device, ip_address, updated_dict):
    """Updates the device IP in the correct dictionary."""
    if device in routers:
        routers[device] = ip_address
    else:
        switches[device] = ip_address

    updated_dict[device] = ip_address


# ---------------------- MAIN FUNCTION ----------------------
def main():
    devices_updated_count = 0
    invalid_ip_list = []
    updated_devices = {}

    display_inventory()

    while True:
        device = input(UPDATE_PROMPT).lower()

        if device == QUIT_OPTION:
            break
        if not validate_device(device):
            print("Device not found on network.\n")
            continue

        ip_address = get_valid_ip(invalid_ip_list)

        update_device(device, ip_address, updated_devices)
        devices_updated_count += 1

        print(f"{device} was updated; the new IP address is {ip_address}")

    # ---------------------- SUMMARY ----------------------
    print("\nSummary:")
    print(f"Number of devices updated: {devices_updated_count}")
    print(f"Updated equipment: {updated_devices}")

    print(f"\nNumber of invalid addresses attempted: {len(invalid_ip_list)}")
    print(f"List of invalid addresses: {invalid_ip_list}")

    print(f"\nUpdated router dictionary: {routers}")
    print(f"Updated switches dictionary: {switches}")


# ---------------------- ENTRY POINT ----------------------
if __name__ == "__main__":
    main()

