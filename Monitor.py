import psutil as ps
import os
import time
from datetime import datetime as dt
from datetime import timedelta as td

def cpu_usage():
    print( """
=====================
         CPU
=====================""")
    print(f"CPU Usage: {ps.cpu_percent()}%")

def memory_usage():
    print( """
=====================
         RAM
=====================""")
    Memory=ps.virtual_memory()
    print(f"Total RAM: {Memory.total/(1024**3):.2f} GB")
    print(f"Available RAM: {Memory.available/(1024**3):.2f} GB")
    print(f"Shared RAM: {Memory.shared/(1024**3):.2f} GB")
    print(f"Cached RAM: {Memory.cached/(1024**3):.2f} GB")
    print(f"Percentage Used: {Memory.percent:.2f}%")

def disk_usage():
    print( """
=====================
         DISK
=====================""")
    Disk=ps.disk_usage('/')
    print(f"Total: {Disk.total/(1024**3):.2f} GB")
    print(f"Used: {Disk.used/(1024**3):.2f} GB")
    print(f"Free: {Disk.free/(1024**3):.2f} GB")
    print(f"Percentage Used {Disk.percent:.2f}%")

from datetime import datetime as dt
import psutil as ps

def time_diff():
    print("""
=====================
       UPTIME
=====================""")
    
    boot_time = dt.fromtimestamp(ps.boot_time())
    current_time = dt.now()

    uptime = current_time - boot_time

    total_seconds = int(uptime.total_seconds())

    days = total_seconds // (24 * 3600)
    total_seconds %= (24 * 3600)

    hours = total_seconds // 3600
    total_seconds %= 3600

    minutes = total_seconds // 60
    seconds = total_seconds % 60

    print(f"Boot Time : {boot_time.strftime('%Y-%m-%d %H:%M:%S')}")
    print(f"Uptime    : {days} Days {hours} Hours {minutes} Minutes {seconds} Seconds")
    
    


while True:
    
    
    os.system('clear')  
    print("""
=========================================
        SYSTEM HEALTH MONITOR
========================================="""
    ) 
    
    cpu_usage()
    memory_usage()
    disk_usage()
    time_diff()
      
    
    time.sleep(2)  
