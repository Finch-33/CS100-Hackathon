import psutil
import json
import os

def runProcessBlocking ():
    filepath = os.path.dirname(os.path.abspath(__file__))
    print(filepath + "/process_blocklist.json")

    with open(filepath + "/process_blocklist.json", "r") as f:
        data = json.load(f);

    processBlockList = data["blocked_processes"]


    for p in psutil.process_iter(['pid', 'name']):
        if p.info['name'] in processBlockList:
            #print(f"finding process: {p.info['name']} (PID: {p.info['pid']})")
            for i in processBlockList:
                if (p.info['name'] == i):
                    p.terminate()

runProcessBlocking()