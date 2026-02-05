from langchain.tools import Tool
from typing import List, Dict, Any
import psutil
import platform
import socket
import os
import time

class MonitoringTools:
    """Comprehensive toolset for Monitoring Agent"""
    
    @staticmethod
    def get_system_metrics(arg: str = "") -> str:
        """Get detailed system metrics (CPU, Memory, Disk)"""
        cpu = psutil.cpu_percent(interval=1)
        mem = psutil.virtual_memory()
        disk = psutil.disk_usage('/')
        return f"CPU: {cpu}%, Memory: {mem.percent}%, Disk: {disk.percent}%"

    @staticmethod
    def check_process_health(process_name: str) -> str:
        """Check if a specific process is running and healthy"""
        for proc in psutil.process_iter(['name', 'status']):
            if proc.info['name'] == process_name:
                return f"Process {process_name} is {proc.info['status']}"
        return f"Process {process_name} not found"

    @staticmethod
    def get_network_io(arg: str = "") -> str:
        """Get network I/O statistics"""
        net = psutil.net_io_counters()
        return f"Sent: {net.bytes_sent}, Received: {net.bytes_recv}"

    @staticmethod
    def get_disk_io(arg: str = "") -> str:
        """Get disk I/O statistics"""
        disk = psutil.disk_io_counters()
        return f"Read: {disk.read_bytes}, Write: {disk.write_bytes}"

    @staticmethod
    def check_connectivity(host: str) -> str:
        """Check connectivity to a host"""
        response = os.system(f"ping -c 1 {host}" if platform.system().lower() != "windows" else f"ping -n 1 {host}")
        return "Connected" if response == 0 else "Disconnected"

    @staticmethod
    def get_top_processes(count: str = "5") -> str:
        """Get top N processes by CPU usage"""
        try:
            n = int(count)
        except:
            n = 5
        procs = sorted(psutil.process_iter(['name', 'cpu_percent']), key=lambda p: p.info['cpu_percent'], reverse=True)[:n]
        return str([f"{p.info['name']}: {p.info['cpu_percent']}%" for p in procs])

    @staticmethod
    def get_memory_info(arg: str = "") -> str:
        """Get detailed memory information"""
        mem = psutil.virtual_memory()
        swap = psutil.swap_memory()
        return f"Total: {mem.total}, Available: {mem.available}, Swap Used: {swap.used}"

    @staticmethod
    def get_cpu_info(arg: str = "") -> str:
        """Get detailed CPU information"""
        return f"Cores: {psutil.cpu_count()}, Freq: {psutil.cpu_freq().current}Mhz"

    @staticmethod
    def get_uptime(arg: str = "") -> str:
        """Get system uptime"""
        return f"Uptime: {time.time() - psutil.boot_time()} seconds"

    @staticmethod
    def list_open_ports(arg: str = "") -> str:
        """List open network ports"""
        conns = psutil.net_connections()
        return str([c.laddr.port for c in conns if c.status == 'LISTEN'][:10])

    @staticmethod
    def check_disk_space(path: str) -> str:
        """Check disk space for specific path"""
        try:
            usage = psutil.disk_usage(path)
            return f"Path: {path}, Free: {usage.free / (1024**3):.2f} GB"
        except Exception as e:
            return f"Error: {e}"

    @staticmethod
    def get_load_average(arg: str = "") -> str:
        """Get system load average"""
        if hasattr(os, 'getloadavg'):
            return str(os.getloadavg())
        return "Load average not supported on Windows"

    @staticmethod
    def get_temperature(arg: str = "") -> str:
        """Get system temperature sensors"""
        if hasattr(psutil, 'sensors_temperatures'):
            return str(psutil.sensors_temperatures())
        return "Temperature sensors not available"

    @staticmethod
    def get_battery_status(arg: str = "") -> str:
        """Get battery status"""
        if hasattr(psutil, 'sensors_battery'):
            return str(psutil.sensors_battery())
        return "Battery info not available"

    @staticmethod
    def get_users(arg: str = "") -> str:
        """Get connected users"""
        return str([u.name for u in psutil.users()])

    @staticmethod
    def check_service_status(service_name: str) -> str:
        """Check status of a system service (mock)"""
        return f"Service {service_name} status: Active (Mock)"

    @staticmethod
    def get_environment_vars(arg: str = "") -> str:
        """Get non-sensitive environment variables"""
        return str({k: v for k, v in os.environ.items() if 'KEY' not in k and 'PASS' not in k})

    @staticmethod
    def check_file_exists(path: str) -> str:
        """Check if file exists"""
        return str(os.path.exists(path))

    @staticmethod
    def read_file_head(path: str) -> str:
        """Read first 5 lines of a file"""
        try:
            with open(path, 'r') as f:
                return "".join([next(f) for _ in range(5)])
        except Exception as e:
            return f"Error: {e}"

    @staticmethod
    def get_system_platform(arg: str = "") -> str:
        """Get system platform details"""
        return f"{platform.system()} {platform.release()}"

    def get_all_tools(self) -> List[Tool]:
        return [
            Tool(name="get_system_metrics", func=self.get_system_metrics, description="Get detailed system metrics (CPU, Memory, Disk)"),
            Tool(name="check_process_health", func=self.check_process_health, description="Check if a specific process is running"),
            Tool(name="get_network_io", func=self.get_network_io, description="Get network I/O statistics"),
            Tool(name="get_disk_io", func=self.get_disk_io, description="Get disk I/O statistics"),
            Tool(name="check_connectivity", func=self.check_connectivity, description="Check connectivity to a host"),
            Tool(name="get_top_processes", func=self.get_top_processes, description="Get top N processes by CPU usage"),
            Tool(name="get_memory_info", func=self.get_memory_info, description="Get detailed memory information"),
            Tool(name="get_cpu_info", func=self.get_cpu_info, description="Get detailed CPU information"),
            Tool(name="get_uptime", func=self.get_uptime, description="Get system uptime"),
            Tool(name="list_open_ports", func=self.list_open_ports, description="List open network ports"),
            Tool(name="check_disk_space", func=self.check_disk_space, description="Check disk space for path"),
            Tool(name="get_load_average", func=self.get_load_average, description="Get system load average"),
            Tool(name="get_temperature", func=self.get_temperature, description="Get system temperature"),
            Tool(name="get_battery_status", func=self.get_battery_status, description="Get battery status"),
            Tool(name="get_users", func=self.get_users, description="Get connected users"),
            Tool(name="check_service_status", func=self.check_service_status, description="Check service status"),
            Tool(name="get_environment_vars", func=self.get_environment_vars, description="Get environment variables"),
            Tool(name="check_file_exists", func=self.check_file_exists, description="Check file existence"),
            Tool(name="read_file_head", func=self.read_file_head, description="Read first lines of file"),
            Tool(name="get_system_platform", func=self.get_system_platform, description="Get system platform details")
        ]
