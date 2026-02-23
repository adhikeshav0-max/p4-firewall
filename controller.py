import subprocess

def send_command(cmd):
    process = subprocess.Popen(
        ['simple_switch_CLI'],
        stdin=subprocess.PIPE,
        stdout=subprocess.PIPE,
        stderr=subprocess.PIPE,
        text=True
    )
    out, err = process.communicate(cmd)
    print(out)

def add_drop_ip(ip):
    cmd = f"table_add firewall_table drop {ip} 0 =>\n"
    send_command(cmd)

def add_drop_port(port):
    cmd = f"table_add firewall_table drop 0.0.0.0 {port} =>\n"
    send_command(cmd)

def remove_all():
    cmd = "table_clear firewall_table\n"
    send_command(cmd)

if __name__ == "__main__":
    print("1. Drop IP")
    print("2. Drop Port")
    print("3. Clear Rules")

    choice = input("Choose: ")

    if choice == "1":
        ip = input("Enter IP: ")
        add_drop_ip(ip)

    elif choice == "2":
        port = input("Enter Port: ")
        add_drop_port(port)

    elif choice == "3":
        remove_all()
