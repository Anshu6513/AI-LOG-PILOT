import pandas as pd
import random

data = {
    "Database Failure": [
        "Database connection refused",
        "Database timeout",
        "Cannot connect to PostgreSQL",
        "Database server down",
        "Connection pool exhausted"
    ],
    "Network Issue": [
        "Connection timed out",
        "Host unreachable",
        "Packet loss detected",
        "Broken pipe",
        "Connection reset by peer"
    ],
    "Memory Exhausted": [
        "Out of memory",
        "Memory allocation failed",
        "Heap space exceeded",
        "Java heap error",
        "Memory limit exceeded"
    ],
    "Storage Full": [
        "Disk full",
        "No space left on device",
        "Filesystem full",
        "Storage exceeded",
        "Write failed due to full disk"
    ],
    "CPU Overload": [
        "CPU usage exceeded 95%",
        "Processor overload",
        "High CPU utilization",
        "CPU spike detected",
        "CPU saturation"
    ],
    "Permission Issue": [
        "Permission denied",
        "Access denied",
        "Unauthorized access",
        "File permission error",
        "Operation not permitted"
    ],
    "Invalid Credentials": [
        "Authentication failed",
        "Invalid username or password",
        "Login failed",
        "Token expired",
        "Access token invalid"
    ],
    "Application Error": [
        "HTTP 500 Internal Server Error",
        "Null pointer exception",
        "Unhandled exception",
        "Application crashed",
        "Segmentation fault"
    ]
}

rows = []

for cause, messages in data.items():
    for _ in range(150):
        rows.append({
            "log_message": random.choice(messages),
            "root_cause": cause
        })

df = pd.DataFrame(rows)
df = df.sample(frac=1).reset_index(drop=True)

df.to_csv("dataset.csv", index=False)

print("Dataset created:", len(df))