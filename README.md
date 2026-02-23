



# 🚀 P4 Software-Defined Firewall with Web Dashboard

A header-based stateless firewall built using:

* P4 (v1model)
* BMv2 (behavioral model)
* Mininet
* Python CLI controller
* Flask Web Dashboard

Implements strict ACL rules using only packet headers.



# 📌 Project Scope (Non-Negotiable)

| Rule | Match                     | Action  |
| ---- | ------------------------- | ------- |
| 1    | Source IP = 10.0.0.2      | DROP    |
| 2    | TCP Destination Port = 80 | DROP    |
| 3    | TCP Destination Port = 22 | ALLOW   |
| 4    | All other traffic         | FORWARD |

✔ Header-based filtering only
✔ No stateful tracking
✔ No DPI
✔ No logging
✔ Optional dynamic rule updates


# 🖥 System Requirements

* Ubuntu 22.04 LTS (Recommended)
* 8GB RAM minimum
* 4 CPU cores recommended
* Python 3.10+



# 📁 Project Structure

```
p4-firewall/
│
├── firewall.p4
├── rules.txt
├── topo.py
├── controller.py
├── webapp.py
├── run.sh
│
├── templates/
│     └── index.html
│
├── static/
│     └── style.css
│
└── README.md
```


# 🔧 STEP 1 — System Dependencies Installation

## Update System

```bash
sudo apt update && sudo apt upgrade -y
```


## Install Core Build Tools

```bash
sudo apt install -y \
git build-essential cmake automake libtool pkg-config \
flex bison \
libgmp-dev libpcap-dev libboost-dev \
python3 python3-pip python3-venv \
tcpdump iperf hping3
```


# 🔧 STEP 2 — Install P4 Compiler (p4c)

```bash
cd ~
git clone https://github.com/p4lang/p4c.git
cd p4c
mkdir build && cd build
cmake ..
make -j$(nproc)
sudo make install
```

Verify:

```bash
p4c --version
```



# 🔧 STEP 3 — Install BMv2

```bash
cd ~
git clone https://github.com/p4lang/behavioral-model.git
cd behavioral-model
./install_deps.sh
./autogen.sh
./configure
make -j$(nproc)
sudo make install
```

Verify:

```bash
simple_switch --version
```


# 🔧 STEP 4 — Install Mininet

```bash
cd ~
git clone https://github.com/mininet/mininet
cd mininet
sudo ./util/install.sh -a
```

Test:

```bash
sudo mn --topo single,2 --controller remote
```

Inside Mininet:

```
pingall
```

Exit:

```
exit
```

If this fails → STOP and fix before proceeding.


# 🐍 STEP 5 — Setup Python Virtual Environment (IMPORTANT)

Navigate to project folder:

```bash
cd ~/p4-firewall
```

Create virtual environment:

```bash
python3 -m venv venv
```

Activate:

```bash
source venv/bin/activate
```

Upgrade pip:

```bash
pip install --upgrade pip
```


# 📦 STEP 6 — Install Python Packages (Inside venv)

```bash
pip install flask
```

Optional (recommended for production extension):

```bash
pip install requests gunicorn
```

Freeze requirements:

```bash
pip freeze > requirements.txt
```

To reinstall later:

```bash
pip install -r requirements.txt
```



# ⚙️ STEP 7 — Compile Firewall

Inside project directory:

```bash
p4c --target bmv2 --arch v1model firewall.p4
```

This generates:

```
firewall.json
```

If JSON is not generated → DO NOT PROCEED.



# ▶️ STEP 8 — Running the Entire System

Make run script executable:

```bash
chmod +x run.sh
```

Run:

```bash
./run.sh
```

This will:

1. Compile P4
2. Start BMv2 switch
3. Load base firewall rules
4. Launch Mininet topology
5. Start Web Dashboard



# 🌐 Web Dashboard Access

Open browser:

```
http://localhost:5000
```

Or from another device:

```
http://<VM-IP>:5000
```



# 🧪 Testing Firewall Rules

Inside Mininet CLI:

### Test 1 — Blocked IP

```
h2 ping h1
```

Expected: DROP



### Test 2 — Block HTTP

```
h1 curl h3:80
```

Expected: DROP


### Test 3 — Allow SSH

```
h1 ssh h3
```

Expected: ALLOW


### Test 4 — Default Forward

```
h1 ping h3
```

Expected: FORWARD


# 🔥 Dynamic Rule Injection

Run controller manually:

```bash
source venv/bin/activate
python controller.py
```

Or use Web Dashboard to:

* Drop IP dynamically
* Drop Port dynamically
* Clear all rules

No switch restart required.



# 🛑 Stopping Everything

Kill all processes:

```bash
sudo pkill simple_switch
sudo mn -c
```

Deactivate venv:

```bash
deactivate
```


# 🧠 Architecture Summary

```
Browser
   ↓
Flask Web Dashboard
   ↓
Python CLI Controller
   ↓
BMv2 simple_switch
   ↓
P4 Firewall Table
   ↓
Packet Drop / Forward
```


# 🚀 Future Improvements

* P4Runtime gRPC controller
* Live rule viewer
* Packet counters
* REST API endpoints
* Authentication system
* Rule priority support
* Stateful firewall extension


# 🎯 Final Result

You now have:

✔ Fully working P4 stateless firewall
✔ Mininet emulation
✔ Dynamic rule injection
✔ Web-based dashboard
✔ Virtual environment isolation
✔ Clean project structure
✔ Production-grade setup guide

