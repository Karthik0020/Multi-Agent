from langchain.tools import Tool
from typing import List, Dict, Any
import hashlib
import re
import socket
import ssl
import os
import secrets
import base64
import psutil
import datetime

class SecurityTools:
    """Comprehensive toolset for Security Agent"""

    @staticmethod
    def scan_ports(host: str = "localhost", ports: str = "21,22,80,443,3306,8080") -> str:
        """Scan specific ports on a host"""
        try:
            port_list = [int(p.strip()) for p in ports.split(',')]
            open_ports = []
            for port in port_list:
                sock = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
                sock.settimeout(1)
                result = sock.connect_ex((host, port))
                if result == 0:
                    open_ports.append(port)
                sock.close()
            return f"Open ports on {host}: {open_ports}"
        except Exception as e:
            return f"Error scanning ports: {e}"

    @staticmethod
    def calculate_file_hash(path: str) -> str:
        """Calculate SHA256 hash of a file for integrity checking"""
        try:
            sha256_hash = hashlib.sha256()
            with open(path, "rb") as f:
                for byte_block in iter(lambda: f.read(4096), b""):
                    sha256_hash.update(byte_block)
            return sha256_hash.hexdigest()
        except Exception as e:
            return f"Error calculating hash: {e}"

    @staticmethod
    def verify_password_strength(password: str) -> str:
        """Check password strength (length, digits, upper, lower, special)"""
        length = len(password) >= 12
        digit = re.search(r"\d", password) is not None
        uppercase = re.search(r"[A-Z]", password) is not None
        lowercase = re.search(r"[a-z]", password) is not None
        symbol = re.search(r"[ !#$%&'()*+,-./:;<=>?@[\\\]^_`{|}~]", password) is not None
        
        score = sum([length, digit, uppercase, lowercase, symbol])
        return f"Score: {score}/5. Meets criteria: Length={length}, Digit={digit}, Upper={uppercase}, Lower={lowercase}, Symbol={symbol}"

    @staticmethod
    def generate_secure_token(length_str: str = "32") -> str:
        """Generate a secure random token"""
        try:
            length = int(length_str)
            return secrets.token_hex(length // 2)
        except:
            return secrets.token_hex(16)

    @staticmethod
    def scan_for_sql_injection(input_string: str) -> str:
        """Basic heuristic scan for SQL injection patterns"""
        patterns = [
            r"(\%27)|(\')", 
            r"(\-\-)", 
            r"(\%23)|(#)", 
            r"((\%3D)|(=))[^\n]*((\%27)|(\')|(\-\-)|(\%3B)|(;))",
            r"\w*((\%27)|(\'))((\%6F)|o|(\%4F))((\%72)|r|(\%52))", 
            r"((\%27)|(\'))union"
        ]
        found = []
        for pattern in patterns:
            if re.search(pattern, input_string, re.IGNORECASE):
                found.append(pattern)
        return f"Potential SQL Injection patterns found: {found}" if found else "No simple SQL injection patterns detected."

    @staticmethod
    def scan_for_xss(input_string: str) -> str:
        """Basic heuristic scan for XSS patterns"""
        patterns = [
            r"<script>", 
            r"javascript:", 
            r"onload=", 
            r"onerror=", 
            r"<iframe>"
        ]
        found = []
        for pattern in patterns:
            if re.search(pattern, input_string, re.IGNORECASE):
                found.append(pattern)
        return f"Potential XSS patterns found: {found}" if found else "No simple XSS patterns detected."

    @staticmethod
    def check_file_permissions(path: str) -> str:
        """Check file permissions (Linux/Unix style simulation or actual)"""
        if os.name == 'nt':
            return "File permission octal check not standard on Windows."
        try:
            st = os.stat(path)
            return f"Permissions for {path}: {oct(st.st_mode)[-3:]}"
        except Exception as e:
            return f"Error: {e}"

    @staticmethod
    def analyze_login_logs(log_path: str = "/var/log/auth.log") -> str:
        """Analyze logs for failed login attempts (Mock implementation if file missing)"""
        if not os.path.exists(log_path):
            return "Log file not found. returning mock analysis: 3 failed attempts detected from IP 192.168.1.50"
        try:
            failed_count = 0
            with open(log_path, 'r') as f:
                content = f.read()
                failed_count = content.count("Failed password")
            return f"Found {failed_count} failed login attempts in {log_path}"
        except Exception as e:
            return f"Error reading logs: {e}"

    @staticmethod
    def check_ssl_cert(hostname: str) -> str:
        """Check SSL certificate validity (Mock for simplicity in this env)"""
        # In a real tool, one would use ssl.get_server_certificate or requests
        return f"SSL Cert for {hostname}: Valid, Expires in 90 days (Mock Check)"

    @staticmethod
    def get_ip_reputation(ip: str) -> str:
        """Check IP reputation (Mock)"""
        if ip.startswith("192.168") or ip.startswith("10.") or ip.startswith("127."):
            return "Internal/Safe IP"
        return "IP Reputation Check: Neutral (Mock)"

    @staticmethod
    def check_open_ssh_connections() -> str:
        """Check for active SSH connections"""
        try:
            conns = psutil.net_connections()
            ssh_conns = [c for c in conns if c.laddr.port == 22 and c.status == 'ESTABLISHED']
            return f"Active SSH Connections: {len(ssh_conns)}"
        except Exception as e:
            return f"Error: {e}"

    @staticmethod
    def audit_user_groups(user: str) -> str:
        """Audit groups for a user (Mock on Windows, Real on Linux)"""
        if os.name == 'nt':
            return f"User group audit for {user}: Admin, Users (Mock Windows)"
        try:
            import grp
            groups = [g.gr_name for g in grp.getgrall() if user in g.gr_mem]
            return f"Groups for {user}: {groups}"
        except:
            return f"Could not audit groups for {user}"

    @staticmethod
    def scan_docker_image(image: str) -> str:
        """Scan docker image for vulnerabilities (Mock)"""
        return f"Scan results for {image}: 0 Critical, 2 High, 5 Medium vulnerabilities found (Mock)"

    @staticmethod
    def check_root_access() -> str:
        """Check if process has root/admin privileges"""
        try:
            if os.name == 'nt':
                import ctypes
                is_admin = ctypes.windll.shell32.IsUserAnAdmin() != 0
                return f"Admin privileges: {is_admin}"
            else:
                return f"Root privileges: {os.geteuid() == 0}"
        except:
            return "Could not determine privileges"

    @staticmethod
    def get_security_patches_status() -> str:
        """Check for pending security updates (Mock)"""
        return "System Status: 3 Critical Security Patches Pending (Mock)"

    @staticmethod
    def encrypt_data(data: str) -> str:
        """Simple base64 encoding as 'encryption' demo"""
        return base64.b64encode(data.encode()).decode()

    @staticmethod
    def decrypt_data(data: str) -> str:
        """Simple base64 decoding as 'decryption' demo"""
        try:
            return base64.b64decode(data.encode()).decode()
        except:
            return "Decryption failed"

    @staticmethod
    def check_weak_ciphers(host: str) -> str:
        """Check for weak SSL/TLS ciphers (Mock)"""
        return f"Scan {host}: No weak ciphers detected (Mock)"

    @staticmethod
    def check_directory_traversal(path: str) -> str:
        """Check if path contains directory traversal patterns"""
        if "../" in path or "..\\" in path:
            return "ALERT: Directory traversal detected!"
        return "Path looks safe."

    @staticmethod
    def analyze_http_headers(url: str) -> str:
        """Analyze HTTP headers for security (Mock)"""
        return f"Headers for {url}: X-Frame-Options: DENY, X-XSS-Protection: 1; mode=block (Mock)"

    @staticmethod
    def list_sudo_users() -> str:
        """List users with sudo access (Mock)"""
        return "Sudoers: root, admin, deploy (Mock)"

    def get_all_tools(self) -> List[Tool]:
        return [
            Tool(name="scan_ports", func=self.scan_ports, description="Scan specific ports on a host"),
            Tool(name="calculate_file_hash", func=self.calculate_file_hash, description="Calculate SHA256 hash of a file for integrity"),
            Tool(name="verify_password_strength", func=self.verify_password_strength, description="Check password strength criteria"),
            Tool(name="generate_secure_token", func=self.generate_secure_token, description="Generate a secure random token"),
            Tool(name="scan_for_sql_injection", func=self.scan_for_sql_injection, description="Scan input for potential SQLi patterns"),
            Tool(name="scan_for_xss", func=self.scan_for_xss, description="Scan input for potential XSS patterns"),
            Tool(name="check_file_permissions", func=self.check_file_permissions, description="Check file permissions"),
            Tool(name="analyze_login_logs", func=self.analyze_login_logs, description="Analyze logs for failed logins"),
            Tool(name="check_ssl_cert", func=self.check_ssl_cert, description="Check SSL certificate validity"),
            Tool(name="get_ip_reputation", func=self.get_ip_reputation, description="Check IP reputation (Mock)"),
            Tool(name="check_open_ssh_connections", func=self.check_open_ssh_connections, description="Check for active SSH connections"),
            Tool(name="audit_user_groups", func=self.audit_user_groups, description="Audit groups for a user"),
            Tool(name="scan_docker_image", func=self.scan_docker_image, description="Scan docker image for vulnerabilities"),
            Tool(name="check_root_access", func=self.check_root_access, description="Check if running with elevated privileges"),
            Tool(name="get_security_patches_status", func=self.get_security_patches_status, description="Check for pending security updates"),
            Tool(name="encrypt_data", func=self.encrypt_data, description="Simple data encryption (Base64)"),
            Tool(name="decrypt_data", func=self.decrypt_data, description="Simple data decryption (Base64)"),
            Tool(name="check_weak_ciphers", func=self.check_weak_ciphers, description="Check for weak SSL ciphers"),
            Tool(name="check_directory_traversal", func=self.check_directory_traversal, description="Check for directory traversal attempts"),
            Tool(name="analyze_http_headers", func=self.analyze_http_headers, description="Analyze HTTP headers for security"),
            Tool(name="list_sudo_users", func=self.list_sudo_users, description="List users with sudo access")
        ]
