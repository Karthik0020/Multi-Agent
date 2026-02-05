from langchain.tools import Tool
from typing import List, Dict, Any
import datetime
import random
import json

class DatabaseTools:
    """Comprehensive toolset for Database Administration Agent"""

    @staticmethod
    def check_connection_status(db_url: str = "default") -> str:
        """Check connection status to the database"""
        # Simulation
        return f"Connection to {db_url}: ESTABLISHED. Latency: 12ms."

    @staticmethod
    def get_active_connections_count() -> str:
        """Get number of active connections"""
        count = random.randint(20, 150)
        return f"Active Connections: {count}"

    @staticmethod
    def analyze_slow_queries(threshold_ms: str = "1000") -> str:
        """Analyze logs for slow queries above threshold"""
        return "Found 3 queries exceeding 1000ms: \n1. SELECT * FROM large_table JOIN ... (1200ms)\n2. UPDATE analytics SET ... (1500ms)"

    @staticmethod
    def check_index_usage(table_name: str) -> str:
        """Check if indexes are being used for a table"""
        return f"Index usage for {table_name}: Primary Key (90% hits), idx_created_at (5% hits), idx_status (0% - unused)"

    @staticmethod
    def validate_schema(table_name: str) -> str:
        """Validate schema consistency for a table"""
        return f"Schema for {table_name}: Valid. 5 columns, constraints met."

    @staticmethod
    def backup_database(db_name: str) -> str:
        """Trigger a database backup"""
        backup_id = f"bkp_{random.randint(1000, 9999)}"
        return f"Backup started for {db_name}. Job ID: {backup_id}"

    @staticmethod
    def restore_database(db_name: str, backup_id: str) -> str:
        """Restore database from a backup"""
        return f"Restore process initiated for {db_name} from {backup_id}. ETA: 15 mins."

    @staticmethod
    def check_replication_lag() -> str:
        """Check replication lag between primary and replicas"""
        lag = float(random.randint(0, 500)) / 1000
        return f"Replication Lag: {lag} seconds (Healthy)"

    @staticmethod
    def get_table_size(table_name: str) -> str:
        """Get the size of a specific table"""
        size_mb = random.randint(10, 5000)
        return f"Table {table_name} size: {size_mb} MB"

    @staticmethod
    def optimize_table(table_name: str) -> str:
        """Run optimization/vacuum on a table"""
        return f"VACUUM ANALYZE completed for {table_name}. Space reclaimed: 15 MB."

    @staticmethod
    def check_deadlocks() -> str:
        """Check for recent deadlocks"""
        return "No deadlocks detected in the last hour."

    @staticmethod
    def get_db_uptime() -> str:
        """Get database instance uptime"""
        days = random.randint(1, 300)
        return f"Uptime: {days} days, 4 hours, 23 minutes."

    @staticmethod
    def list_databases() -> str:
        """List all databases in the cluster"""
        return "Databases: [app_production, app_staging, postgres, analytics_db]"

    @staticmethod
    def check_user_privileges(username: str) -> str:
        """Check privileges for a database user"""
        return f"User {username}: GRANT SELECT, INSERT, UPDATE on app_production.*"

    @staticmethod
    def execute_maintenance_window() -> str:
        """Trigger scheduled maintenance tasks"""
        return "Maintenance window started: Reindexing, Vacuuming, Log rotation."

    @staticmethod
    def check_disk_usage_db() -> str:
        """Check disk usage for data directory"""
        return "Data Directory Usage: 45% (450GB / 1TB)"

    @staticmethod
    def flush_query_cache() -> str:
        """Flush the query cache"""
        return "Query cache flushed successfully."

    @staticmethod
    def get_db_version() -> str:
        """Get database version information"""
        return "PostgreSQL 14.5 (Ubuntu 14.5-1.pgdg20.04+1)"

    @staticmethod
    def check_data_integrity() -> str:
        """Run data integrity checks"""
        return "Integrity Check: PASSED. No corruption detected."

    @staticmethod
    def list_locks() -> str:
        """List current locks held by transactions"""
        return "Locks: 2 RowExcusiveLocks on 'orders' table."

    @staticmethod
    def get_transaction_stats() -> str:
        """Get transaction commit/rollback statistics"""
        return "Transactions (Last 1hr): Commited: 15000, Rolled back: 23"

    def get_all_tools(self) -> List[Tool]:
        return [
            Tool(name="check_connection_status", func=self.check_connection_status, description="Check DB connection"),
            Tool(name="get_active_connections_count", func=self.get_active_connections_count, description="Get active connection count"),
            Tool(name="analyze_slow_queries", func=self.analyze_slow_queries, description="Analyze slow queries"),
            Tool(name="check_index_usage", func=self.check_index_usage, description="Check index usage stats"),
            Tool(name="validate_schema", func=self.validate_schema, description="Validate table schema"),
            Tool(name="backup_database", func=self.backup_database, description="Backup database"),
            Tool(name="restore_database", func=self.restore_database, description="Restore database"),
            Tool(name="check_replication_lag", func=self.check_replication_lag, description="Check replication lag"),
            Tool(name="get_table_size", func=self.get_table_size, description="Get table size"),
            Tool(name="optimize_table", func=self.optimize_table, description="Optimize/Vacuum table"),
            Tool(name="check_deadlocks", func=self.check_deadlocks, description="Check for deadlocks"),
            Tool(name="get_db_uptime", func=self.get_db_uptime, description="Get database uptime"),
            Tool(name="list_databases", func=self.list_databases, description="List all databases"),
            Tool(name="check_user_privileges", func=self.check_user_privileges, description="Check user privileges"),
            Tool(name="execute_maintenance_window", func=self.execute_maintenance_window, description="Run maintenance"),
            Tool(name="check_disk_usage_db", func=self.check_disk_usage_db, description="Check DB disk usage"),
            Tool(name="flush_query_cache", func=self.flush_query_cache, description="Flush query cache"),
            Tool(name="get_db_version", func=self.get_db_version, description="Get DB version"),
            Tool(name="check_data_integrity", func=self.check_data_integrity, description="Check data integrity"),
            Tool(name="list_locks", func=self.list_locks, description="List active locks"),
            Tool(name="get_transaction_stats", func=self.get_transaction_stats, description="Get transaction stats")
        ]
