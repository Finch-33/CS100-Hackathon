import os
import json
import tkinter as tk
from tkinter import PhotoImage
from process_blocking import runProcessBlocking
from api import check_solved



#Main window
root = tk.Tk()
root.geometry("660x480")
root.title("LeetCode or DIE")

filepath = os.path.dirname(os.path.abspath(__file__))
username = " "
#Function to open window for changing username
def changeUserWindow():
    userWindow = tk.Toplevel(root)
    userWindow.geometry("300x100")
    userWindow.title("Login")
    userLabel = tk.Label(userWindow, text="Enter LeetCode Username:").pack()
    userEntry = tk.Entry(userWindow, textvariable=username).pack()
    userSaveButton = tk.Button(userWindow, text="Save", command=saveUsername).pack()


#Saves username to a json file
def saveUsername():
    #username.get()
    f = open(filepath + "/userInfo.json", "w")
    f.write(username)


def checkIfDone():
    check_solved()


#Top menu buttons
menu = tk.Menu(root)
root.config(menu=menu)
startButton = menu.add_command(label="Start", command = runProcessBlocking)
userButton = menu.add_command(label="User", command = changeUserWindow)


#Top Label
dailyLabel = tk.Label(root, text="Daily Problem Completed?", font=("Arial", 24, "bold")).pack()


#Label to display emotion
img = PhotoImage(file=filepath+"/sprites/smily.png")
emojiLabel = tk.Label(root, image=img).pack()


#Check if done Button to stop
userButton = menu.add_command(label="User", command = checkIfDone)

#List of blocked applications
blockedAppLabel = tk.Label(root, text="Blocked Applications:", font=("Arial", 16, "bold")).pack()
blockedAppList = tk.Listbox(root, activestyle = 'dotbox')

#Fills blockedAppList with application names
with open(filepath + "/process_blocklist.json", "r") as f:
    data = json.load(f)
processBlockList = data["blocked_processes"]
for i in range(0, len(processBlockList)):
    blockedAppList.insert(i, processBlockList[i])
blockedAppList.pack()


#Buttons to add and remove applications
removeAppButton = tk.Button(root, text="Remove").pack()
addAppLabel = tk.Label(root, text="Application to add:", font=("Arial", 12, "bold")).pack()
addAppEntry = tk.Entry(root).pack()
addAppButton = tk.Button(root, text="Add").pack()



root.mainloop()