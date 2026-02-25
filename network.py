from mininet.topo import Topo
from mininet.net import Mininet
from mininet.node import OVSSwitch, Controller
from mininet.cli import CLI
from mininet.link import TCLink

class VLANProject(Topo):
    def build(self):
        switch = self.addSwitch('s1')

        # VLAN 10
        h1 = self.addHost('h1')
        h2 = self.addHost('h2')
        self.addLink(h1, switch)
        self.addLink(h2, switch)

        # VLAN 20
        h3 = self.addHost('h3')
        h4 = self.addHost('h4')
        self.addLink(h3, switch)
        self.addLink(h4, switch)

topo = VLANProject()
net = Mininet(topo=topo, controller=Controller, link=TCLink, switch=OVSSwitch)
net.start()

# VLAN tagging
s1 = net.get('s1')
s1.cmd('ovs-vsctl set port s1-eth1 tag=10')  # h1
s1.cmd('ovs-vsctl set port s1-eth2 tag=10')  # h2
s1.cmd('ovs-vsctl set port s1-eth3 tag=20')  # h3
s1.cmd('ovs-vsctl set port s1-eth4 tag=20')  # h4

# IP assignment
net.get('h1').cmd('ifconfig h1-eth0 10.0.10.1/24 up')
net.get('h2').cmd('ifconfig h2-eth0 10.0.10.2/24 up')
net.get('h3').cmd('ifconfig h3-eth0 10.0.20.1/24 up')
net.get('h4').cmd('ifconfig h4-eth0 10.0.20.2/24 up')

CLI(net)
net.stop()
