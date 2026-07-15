import psutil as ps
import os
import time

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
    
    time.sleep(2)
    
