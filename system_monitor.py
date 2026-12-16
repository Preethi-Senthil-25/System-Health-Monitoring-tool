"""
System Health Monitoring Tool
Collects basic system metrics, checks configurable thresholds,
scans a log file for common errors, and saves a JSON report.
"""
import argparse
import json
import logging
import platform
import shutil
import socket
from datetime import datetime, timezone
from pathlib import Path

import psutil

BASE_DIR = Path(__file__).resolve().parent
REPORT_DIR = BASE_DIR / "reports"
LOG_DIR = BASE_DIR / "logs"

logging.basicConfig(
    filename=LOG_DIR / "monitor.log",
    level=logging.INFO,
    format="%(asctime)s | %(levelname)s | %(message)s",
)

def collect_metrics():
    disk = shutil.disk_usage("/")
    memory = psutil.virtual_memory()
    boot_time = datetime.fromtimestamp(psutil.boot_time(), tz=timezone.utc)

    return {
        "hostname": socket.gethostname(),
        "operating_system": platform.platform(),
        "cpu_usage_percent": psutil.cpu_percent(interval=1),
        "memory_usage_percent": memory.percent,
        "memory_total_gb": round(memory.total / (1024 ** 3), 2),
        "disk_usage_percent": round(disk.used / disk.total * 100, 2),
        "disk_total_gb": round(disk.total / (1024 ** 3), 2),
        "uptime_hours": round((datetime.now(timezone.utc) - boot_time).total_seconds() / 3600, 2),
        "top_processes": get_top_processes(),
    }

def get_top_processes(limit=5):
    processes = []
    for proc in psutil.process_iter(["pid", "name", "memory_percent"]):
        try:
            info = proc.info
            processes.append({
                "pid": info["pid"],
                "name": info["name"] or "unknown",
                "memory_percent": round(info["memory_percent"] or 0, 2),
            })
        except (psutil.NoSuchProcess, psutil.AccessDenied):
            continue
    return sorted(processes, key=lambda item: item["memory_percent"], reverse=True)[:limit]

def check_thresholds(metrics, cpu_limit, memory_limit, disk_limit):
    checks = {
        "cpu": (metrics["cpu_usage_percent"], cpu_limit),
        "memory": (metrics["memory_usage_percent"], memory_limit),
        "disk": (metrics["disk_usage_percent"], disk_limit),
    }
    alerts = []
    for name, (value, limit) in checks.items():
        if value >= limit:
            alerts.append(f"{name.upper()} usage is {value}% (threshold: {limit}%).")
    return alerts

def scan_log_file(log_path):
    keywords = ("error", "failed", "critical", "warning")
    matches = []
    path = Path(log_path)
    if not path.exists():
        return {"file": str(path), "found": False, "matches": []}

    with path.open("r", encoding="utf-8", errors="ignore") as log_file:
        for line_number, line in enumerate(log_file, start=1):
            if any(word in line.lower() for word in keywords):
                matches.append({"line": line_number, "message": line.strip()})
    return {"file": str(path), "found": True, "matches": matches}

def main():
    parser = argparse.ArgumentParser(description="Collect system health metrics and inspect a log file.")
    parser.add_argument("--log-file", default=str(BASE_DIR / "sample_logs" / "system.log"))
    parser.add_argument("--cpu-limit", type=float, default=80)
    parser.add_argument("--memory-limit", type=float, default=80)
    parser.add_argument("--disk-limit", type=float, default=85)
    args = parser.parse_args()

    LOG_DIR.mkdir(exist_ok=True)
    REPORT_DIR.mkdir(exist_ok=True)

    metrics = collect_metrics()
    alerts = check_thresholds(metrics, args.cpu_limit, args.memory_limit, args.disk_limit)
    log_results = scan_log_file(args.log_file)

    report = {
        "generated_at_utc": datetime.now(timezone.utc).isoformat(),
        "system_metrics": metrics,
        "health_status": "ATTENTION REQUIRED" if alerts else "HEALTHY",
        "alerts": alerts,
        "log_analysis": log_results,
    }

    report_path = REPORT_DIR / "latest_report.json"
    report_path.write_text(json.dumps(report, indent=4), encoding="utf-8")
    logging.info("System monitoring run completed. Status: %s", report["health_status"])

    print("\n=== SYSTEM HEALTH REPORT ===")
    print(f"Host: {metrics['hostname']}")
    print(f"OS: {metrics['operating_system']}")
    print(f"CPU: {metrics['cpu_usage_percent']}% | Memory: {metrics['memory_usage_percent']}%")
    print(f"Disk: {metrics['disk_usage_percent']}% | Uptime: {metrics['uptime_hours']} hours")
    print(f"Status: {report['health_status']}")
    if alerts:
        for alert in alerts:
            print(f"ALERT: {alert}")
    else:
        print("No resource threshold alerts.")
    print(f"Log matches: {len(log_results['matches'])}")
    print(f"JSON report saved to: {report_path}")

if __name__ == "__main__":
    main()
