# In h1 xterm
from scapy.all import *
from scapy.layers.l2 import ARP, Ether

# ARP to discover h2
arp_req = ARP(pdst="10.0.10.2")
eth = Ether(dst="ff:ff:ff:ff:ff:ff")
packet = eth/arp_req
ans, _ = srp(packet, timeout=2)
ans.summary()

# Send ICMP Ping
sr(IP(dst="10.0.10.2")/ICMP())
