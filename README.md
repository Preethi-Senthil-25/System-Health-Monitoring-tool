# System-Health-Monitoring-tool
A Python-based system monitoring tool that tracks CPU, memory, disk usage, and system uptime, detects resource threshold alerts, analyzes system logs, and generates JSON health reports. Built to demonstrate system administration and troubleshooting fundamentals.

Overview

The System Health Monitoring and Log Analysis Tool is a Python-based project designed to monitor essential system resources and identify potential system performance issues.

It collects CPU utilization, memory consumption, disk usage, and system uptime. It also analyzes log files to identify warnings, errors, and critical events. The collected information is stored in a structured JSON report for easier monitoring and troubleshooting.

This project demonstrates fundamental concepts of system administration, resource monitoring, log analysis, and automated reporting.

Features

- CPU Monitoring: Tracks real-time CPU utilization.
- Memory Monitoring: Monitors RAM usage and available memory.
- Disk Monitoring: Checks disk space utilization.
- System Uptime: Calculates how long the system has been running.
- Process Monitoring: Identifies processes consuming the highest memory.
- Threshold-Based Alerts: Detects resource usage exceeding predefined limits.
- Log Analysis: Identifies WARNING, ERROR, FAILED, and CRITICAL messages.
- JSON Reporting: Generates structured system health reports.
- Execution Logging: Maintains monitoring execution history.

Technologies Used

- Python
- Psutil
- JSON
- Linux and Windows fundamentals
- System Administration
- Log Analysis

Project Structure

system-health-monitoring-tool/
│
├── system_monitor.py
├── requirements.txt
├── README.md
├── .gitignore
│
├── sample_logs/
│   └── system.log
│
├── logs/
│   └── monitor.log
│
└── reports/
    └── latest_report.json

Note: The logs and reports directories are automatically generated when the application runs.

Installation and Setup

Step 1: Clone the Repository

git clone https://github.com/YOUR-USERNAME/system-health-monitoring-tool.git

Step 2: Navigate to the Project Directory

cd system-health-monitoring-tool

Step 3: Create a Virtual Environment

python -m venv venv

Activate it:

Windows:

venv\Scripts\activate

Linux:

source venv/bin/activate

Step 4: Install Dependencies

pip install -r requirements.txt

Execution

Run the monitoring application:

python system_monitor.py

The application collects system metrics, checks resource thresholds, analyzes the sample log file, and generates a JSON report.

Custom Monitoring Thresholds

Users can customize resource utilization thresholds.

python system_monitor.py --cpu-limit 70 --memory-limit 75 --disk-limit 80

Analyze a Custom Log File

python system_monitor.py --log-file "path/to/system.log"

Replace the path with the location of your log file.

Sample Output

=== SYSTEM HEALTH REPORT ===

Host: workstation
OS: Windows/Linux

CPU: 25.4%
Memory: 48.2%
Disk: 65.1%

Uptime: 24.5 hours

Status: HEALTHY

No resource threshold alerts.

Log matches: 3

JSON report saved successfully.

Note: Actual values depend on the system on which the application is executed.

Applications

- Basic system performance monitoring
- Identifying high resource utilization
- Understanding system log analysis
- Supporting basic troubleshooting activities
- Learning system administration concepts

Future Enhancements

- Automated email notifications for critical alerts.
- Graphical dashboard for system performance visualization.
- Scheduled monitoring using task schedulers.
- Historical performance tracking.
- Advanced log filtering and categorization.

Learning Outcomes

Through this project, the following concepts are demonstrated:

- Python scripting and automation.
- Operating system resource monitoring.
- CPU, memory, and disk management fundamentals.
- Process inspection.
- Log analysis and basic troubleshooting.
- Threshold-based monitoring.
- JSON data handling and report generation.

Author

Preethi S

GitHub: https://github.com/Preethi-Senthil-25
