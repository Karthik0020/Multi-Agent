from prometheus_client import Counter, Histogram, Gauge, make_asgi_app

# Define metrics
AGENT_EXECUTION_TIME = Histogram(
    "agent_execution_seconds",
    "Time spent executing agent tasks",
    ["agent_name", "task_type"]
)

AGENT_ERRORS = Counter(
    "agent_errors_total",
    "Total number of agent errors",
    ["agent_name", "error_type"]
)

SYSTEM_METRICS = Gauge(
    "system_metrics",
    "System resource usage",
    ["metric_type", "host"]
)

INCIDENTS_TOTAL = Counter(
    "incidents_created_total",
    "Total incidents created",
    ["severity", "agent"]
)

API_REQUEST_LATENCY = Histogram(
    "api_request_latency_seconds",
    "API Request Latency",
    ["method", "endpoint"]
)

# Create ASGI app for exposing metrics
metrics_app = make_asgi_app()
