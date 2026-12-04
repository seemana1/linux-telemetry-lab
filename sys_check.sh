#!/usr/bin/env bash
echo "=== Linux System & Network Health Report ==="
echo "Timestamp: $(date -u)"
echo "Uptime:    $(uptime -p)"
echo "Memory:    $(free -h | awk '/^Mem:/ {print $3 " used / " $2 " total"}')"
echo "Disk (/):  $(df -h / | awk 'NR==2 {print $3 " used / " $2 " (" $5 ")"}')"
echo "Ping 8.8.8.8 (Google DNS):"
ping -c 3 8.8.8.8 | tail -n 2
