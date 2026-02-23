#!/bin/bash

echo "Cleaning old processes..."
sudo pkill simple_switch
sudo rm -f /tmp/bmv2*
sudo mn -c

echo "Compiling P4..."
p4c --target bmv2 --arch v1model firewall.p4

echo "Starting BMv2 switch..."
sudo simple_switch --log-console firewall.json &
sleep 2

echo "Loading base rules..."
simple_switch_CLI < rules.txt
sleep 1

echo "Starting Mininet..."
sudo python3 topo.py &
sleep 2

echo "Starting Web Dashboard..."
venv/bin/python webapp.py
