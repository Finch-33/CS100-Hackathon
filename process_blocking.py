#import psutil
import json
import os
import io

filepath = os.path.dirname(os.path.abspath(__file__))
print(filepath + "/process_blocklist.json")

with open(filepath + "/process_blocklist.json", "r") as f:
    data = json.load(f);

processBlockList = data["blocked_processes"]

for i in processBlockList:
    print(i);
