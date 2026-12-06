import psutil
import json
import os

def runProcessBlocking():
    path = os.path.join(os.path.dirname(os.path.abspath(__file__)), "process_blocklist.json")
    with open(path) as f:
        blocked = {n.lower() for n in json.load(f)["blocked_processes"]}

    for p in psutil.process_iter(['name']):
        name = p.info['name']
        if name and name.lower() in blocked:
            try:
                p.terminate()
            except (psutil.NoSuchProcess, psutil.AccessDenied):
                pass