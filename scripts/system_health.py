import psutil
from datetime import datetime

CPU_THRESHOLD = 80
MEM_THRESHOLD = 80
DISK_THRESHOLD = 80
PROC_THRESHOLD = 300

cpu = psutil.cpu_percent(interval=1)
mem = psutil.virtual_memory().percent
disk = psutil.disk_usage('C:\\').percent
procs = len(psutil.pids())
now = datetime.now().strftime("%Y-%m-%d %H:%M:%S")

print(f"[{now}] CPU: {cpu}% | MEM: {mem}% | DISK: {disk}% | PROCS: {procs}")

if cpu > CPU_THRESHOLD:
    print(f"[{now}] ALERT: High CPU usage ({cpu}%)")
if mem > MEM_THRESHOLD:
    print(f"[{now}] ALERT: High Memory usage ({mem}%)")
if disk > DISK_THRESHOLD:
    print(f"[{now}] ALERT: High Disk usage ({disk}%)")
if procs > PROC_THRESHOLD:
    print(f"[{now}] ALERT: High Process count ({procs})")
