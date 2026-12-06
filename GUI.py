import os
import json
import tkinter as tk
from tkinter import PhotoImage
from process_blocking import runProcessBlocking
from api import check_solved

BLOCKER_INTERVAL = 3000  # Interval in milliseconds for checking blocked processes
STATUS_CHECK_INTERVAL = 30000  # Interval in milliseconds for checking daily problem status

#Main window
root = tk.Tk()
root.geometry("660x480")
root.title("LeetCode or DIE")
root.resizable(False, False)
filepath = os.path.dirname(os.path.abspath(__file__))
global username
username = tk.StringVar()

# Process blocking stuff
# Start off so the daily check happens first
blockBannedProcesses = tk.BooleanVar(value=False) # For some reason I can't comprehend, you need to do this or you can't set the boolean to true inside a function because for some reason python creates a new local variable instead of just modifying the global one!!! Why the hell does it work like that??? 

def startBlocker():
    blockBannedProcesses.set(True)
def stopBlocker():
    blockBannedProcesses.set(False)

def changeUserWindow():
    userWindow = tk.Toplevel(root)
    userWindow.resizable(False, False)
    userWindow.geometry(f"300x100+{root.winfo_x()+180}+{root.winfo_y()+190}")
    userWindow.transient(root)  # Keep the user window on top of the main window
    userWindow.lift() #Bring the user window to the front
    userWindow.grab_set()  # Block interaction with the main window until the user window is closed\
    userWindow.title("Login")
    
    tk.Label(userWindow, text="Enter LeetCode Username:").pack()
    tk.Entry(userWindow, textvariable=username).pack()
    tk.Button(
            userWindow,
            text="Save",
            command=lambda: [saveUsername(), userWindow.destroy()]
        ).pack()
    
#Top menu buttons
menu = tk.Menu(root)
root.config(menu=menu)
#Button to change user
userButton = menu.add_command(label="User", command = changeUserWindow)

#Saves username to a json file
def saveUsername():
    username.set(username.get().strip())
    with open(filepath + "/userInfo.json", "w") as f:
        json.dump({"username": username.get()}, f, indent=4)
    print(f"Saved username: {username.get()}")
    refreshStatus()

def readUsername():
    try:
        with open(filepath + "/userInfo.json", "r") as f:
            data = json.load(f)
            username.set(data.get("username", ""))
    except (FileNotFoundError, json.JSONDecodeError):
        username.set("")

def blockerLoop():
    try:
        if blockBannedProcesses.get():
            runProcessBlocking()
    except Exception as e:
        print(f"Blocker error: {e}")
    root.after(BLOCKER_INTERVAL, blockerLoop)

#Top Label
dailyLabel = tk.Label(root, text="Daily Problem Completed?", font=("Arial", 24, "bold"))
dailyLabel.pack()

#Label to display emotion
happyImg = PhotoImage(file=filepath+"/sprites/smily.png")
sadImg = PhotoImage(file=filepath+"/sprites/frowny.png")
emojiLabel = tk.Label(root, image=happyImg)
emojiLabel.pack()

#List of blocked applications
blockedAppLabel = tk.Label(root, text="Blocked Applications:", font=("Arial", 16, "bold")).pack()
blockedAppList = tk.Listbox(root, activestyle = 'dotbox')

#Fills blockedAppList with application names
def populateBlockedProcessList():
    blockedAppList.delete(0, tk.END)
    with open(filepath + "/process_blocklist.json", "r") as f:
        data = json.load(f)
    processBlockList = data["blocked_processes"]
    for i in range(0, len(processBlockList)):
        blockedAppList.insert(i, processBlockList[i])
    blockedAppList.pack()

populateBlockedProcessList()

#Functionality for the add and remove buttons for the blocked process list.
def addDataToBlockerFile(): 
    print("Button pressed.")
    programName = addAppEntry.get()
    if ".exe" in programName :
        with open(filepath + "/process_blocklist.json", "r+", encoding="utf-8") as f:
            data = json.load(f)
            prcList = data["blocked_processes"]
            prcList.append(programName)
            jsonDat = {
                "blocked_processes" : prcList
            }
            f.seek(0)
            f.truncate(0)
            json.dump(data, f, indent=None)
    populateBlockedProcessList()

def removeDataFromBlockerFile():
    itemIndex = blockedAppList.curselection()
    itemName = blockedAppList.get(itemIndex)
    with open(filepath + "/process_blocklist.json", "r+", encoding="utf-8") as f:
        data = json.load(f)
        prcList = data["blocked_processes"]
        if itemName in prcList:
            prcList.remove(itemName)
        jsonDat = {
            "blocked_processes" : prcList
        }
        f.seek(0)
        f.truncate(0)
        json.dump(data, f, indent=None)
    populateBlockedProcessList()


#Buttons to add and remove applications
removeAppButton = tk.Button(root, text="Remove", command=removeDataFromBlockerFile).pack()
addAppLabel = tk.Label(root, text="Application to add:", font=("Arial", 12, "bold")).pack()
addAppEntry = tk.Entry(root)
addAppEntry.pack()
addAppButton = tk.Button(root, text="Add", command=addDataToBlockerFile).pack()

def applyResult(result):
    if "err" in result:
        # API/network failure: leave the blocker in whatever state it was in.
        dailyLabel.config(text=f"Error: {result['err']}", fg="orange")
        return

    solved, daily, debug_info = result["ok"]
    if solved:
        stopBlocker()
        dailyLabel.config(text=f"✓ Completed: {daily['title']}", fg="green")
        emojiLabel.config(image=happyImg)
        emojiLabel.image = happyImg
    else:
        startBlocker()   # re-arm blocking (e.g. after the daily rolls over)
        dailyLabel.config(text=f"✗ Not Completed: {daily['title']}", fg="red")
        emojiLabel.config(image=sadImg)
        emojiLabel.image = sadImg
    print(debug_info)

def refreshStatus():
    name = username.get().strip()
    if not name:
        dailyLabel.config(text="Set your username (User menu)", fg="orange")
        return
    try:
        result = {"ok": check_solved(name)}
    except Exception as e:
        result = {"err": e}
    applyResult(result)

def statusLoop():
    refreshStatus()
    root.after(STATUS_CHECK_INTERVAL, statusLoop)


#Button to force refresh
#userButton = menu.add_command(label="Refresh", command = refreshStatus) Doesn't actually do anything. Can be removed.

def main():
    readUsername()
    if username.get() == "":
        changeUserWindow()
    blockerLoop() # Starts the process blocker loop. Does NOT enable process blocking
    statusLoop()  # Starts the daily problem status check loop
    root.mainloop()

if __name__ == "__main__":
    main()