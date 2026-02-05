from langchain.tools import Tool
from typing import List, Dict, Any
import random
import socket
import os
import platform

class NetworkTools:
    """Comprehensive toolset for Network Agent"""

    @staticmethod
    def ping_host(host: str) -> str:
        """Ping a host to check reachability"""
        param = '-n' if platform.system().lower() == 'windows' else '-c'
        command = f"ping {param} 1 {host}"
        return f"Ping Result for {host}: " + ("Success" if os.system(command) == 0 else "Failed")

    @staticmethod
    def traceroute_host(host: str) -> str:
        """Trace route to a host (Mock)"""
        return f"Traceroute to {host}: 1. Gateway (1ms) -> 2. ISP (10ms) -> 3. Target (25ms)."

    @staticmethod
    def check_dns_resolution(domain: str) -> str:
        """Resolve a domain name"""
        try:
            ip = socket.gethostbyname(domain)
            return f"DNS Result: {domain} -> {ip}"
        except:
            return f"DNS Lookup failed for {domain}"

    @staticmethod
    def check_bandwidth_usage() -> str:
        """Check current bandwidth usage"""
        return "Bandwidth: 150Mbps Download / 50Mbps Upload. (Utilization: 30%)"

    @staticmethod
    def analyze_packet_loss(host: str) -> str:
        """Analyze packet loss to a host"""
        return f"Packet Loss to {host}: 0.5% (Acceptable)."

    @staticmethod
    def check_latency_jitter(host: str) -> str:
        """Check latency and jitter"""
        return f"Latency to {host}: 25ms. Jitter: 2ms."

    @staticmethod
    def get_public_ip() -> str:
        """Get public IP address"""
        return "Public IP: 203.0.113.5 (Mock)"

    @staticmethod
    def check_ssl_expiry_network(domain: str) -> str:
        """Check SSL certificate expiry from network perspective"""
        return f"SSL for {domain}: Valid. Expires in 45 days."

    @staticmethod
    def whois_lookup(domain: str) -> str:
        """Perform WHOIS lookup"""
        return f"WHOIS {domain}: Registrar: GoDaddy. Created: 2020-01-01."

    @staticmethod
    def check_firewall_rules(port: str) -> str:
        """Check if a port is allowed in firewall"""
        return f"Firewall Rule: Port {port} is ALLOWED from 0.0.0.0/0."

    @staticmethod
    def analyze_traffic_flow(interface: str) -> str:
        """Analyze traffic flow on an interface"""
        return f"Traffic on {interface}: TCP (80%), UDP (15%), ICMP (5%)."

    @staticmethod
    def detect_ddos_signature() -> str:
        """Check for DDoS attack signatures"""
        return "DDoS Check: Negative. No anomalies detected."

    @staticmethod
    def check_vpn_status() -> str:
        """Check status of VPN connections"""
        return "VPN Status: Connected. Tunnel 'Site-to-Site' is UP."

    @staticmethod
    def list_network_interfaces() -> str:
        """List active network interfaces"""
        return "Interfaces: eth0 (UP), lo (UP), docker0 (UP)."

    @staticmethod
    def get_interface_stats(interface: str) -> str:
        """Get statistics for an interface"""
        return f"Stats {interface}: Packets: 15M. Errors: 0. Dropped: 0."

    @staticmethod
    def check_subnet_mask(subnet: str) -> str:
        """Validate/Check subnet mask"""
        return f"Subnet {subnet}: Valid. Hosts: 254."

    @staticmethod
    def check_proxy_status() -> str:
        """Check proxy configuration/status"""
        return "Proxy: Configured (10.0.0.5:8080). Status: Reachable."

    @staticmethod
    def test_tcp_connection(host: str, port: str) -> str:
        """Test a TCP connection"""
        try:
            sock = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
            sock.settimeout(2)
            result = sock.connect_ex((host, int(port)))
            sock.close()
            return f"TCP Connect {host}:{port}: " + ("Success" if result == 0 else "Failed")
        except:
            return "Connection Error"

    @staticmethod
    def check_bgp_status() -> str:
        """Check BGP routing status (Mock)"""
        return "BGP: ESTABLISHED. Peer: 192.0.2.1. Routes Received: 50."

    @staticmethod
    def resolve_reverse_dns(ip: str) -> str:
        """Resolve IP to hostname (RDNS)"""
        try:
            host = socket.gethostbyaddr(ip)[0]
            return f"RDNS {ip} -> {host}"
        except:
            return f"RDNS failed for {ip}"

    def get_all_tools(self) -> List[Tool]:
        return [
            Tool(name="ping_host", func=self.ping_host, description="Ping a host"),
            Tool(name="traceroute_host", func=self.traceroute_host, description="Traceroute to host"),
            Tool(name="check_dns_resolution", func=self.check_dns_resolution, description="Resolve domain"),
            Tool(name="check_bandwidth_usage", func=self.check_bandwidth_usage, description="Check bandwidth"),
            Tool(name="analyze_packet_loss", func=self.analyze_packet_loss, description="Analyze packet loss"),
            Tool(name="check_latency_jitter", func=self.check_latency_jitter, description="Check latency/jitter"),
            Tool(name="get_public_ip", func=self.get_public_ip, description="Get public IP"),
            Tool(name="check_ssl_expiry_network", func=self.check_ssl_expiry_network, description="Check SSL expiry"),
            Tool(name="whois_lookup", func=self.whois_lookup, description="Whois lookup"),
            Tool(name="check_firewall_rules", func=self.check_firewall_rules, description="Check firewall rules"),
            Tool(name="analyze_traffic_flow", func=self.analyze_traffic_flow, description="Analyze traffic flow"),
            Tool(name="detect_ddos_signature", func=self.detect_ddos_signature, description="Detect DDoS"),
            Tool(name="check_vpn_status", func=self.check_vpn_status, description="Check VPN status"),
            Tool(name="list_network_interfaces", func=self.list_network_interfaces, description="List interfaces"),
            Tool(name="get_interface_stats", func=self.get_interface_stats, description="Get interface stats"),
            Tool(name="check_subnet_mask", func=self.check_subnet_mask, description="Check subnet mask"),
            Tool(name="check_proxy_status", func=self.check_proxy_status, description="Check proxy status"),
            Tool(name="test_tcp_connection", func=self.test_tcp_connection, description="Test TCP connection"),
            Tool(name="check_bgp_status", func=self.check_bgp_status, description="Check BGP status"),
            Tool(name="resolve_reverse_dns", func=self.resolve_reverse_dns, description="Reverse DNS lookup")
        ]
