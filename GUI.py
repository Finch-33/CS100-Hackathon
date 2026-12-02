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
root.resizable(False, False)
filepath = os.path.dirname(os.path.abspath(__file__))
global username
username = tk.StringVar()

#Function to open window for changing username
def changeUserWindow():
    userWindow = tk.Toplevel(root)
    userWindow.resizable(False, False)
    userWindow.geometry(f"300x100+{root.winfo_x()+180}+{root.winfo_y()+190}")
    userWindow.transient(root)  # Keep the user window on top of the main window
    userWindow.lift() #Bring the user window to the front
    userWindow.grab_set()  # Block interaction with the main window until the user window is closed\
    userWindow.title("Login")
    
    userLabel = tk.Label(userWindow, text="Enter LeetCode Username:").pack()
    userEntry = tk.Entry(userWindow, textvariable=username).pack()
    userSaveButton = tk.Button(
            userWindow,
            text="Save",
            command=lambda: [saveUsername(), userWindow.destroy()]
        ).pack()
    


#Saves username to a json file
def saveUsername():
    with open(filepath + "/userInfo.json", "w") as f:
        json.dump({"username": username.get()}, f, indent=4)
    print(f"Saved username: {username.get()}")
    checkIfDone()  # Refresh the status after saving the username

#Top menu buttons
menu = tk.Menu(root)
root.config(menu=menu)
startButton = menu.add_command(label="Start", command = runProcessBlocking)
userButton = menu.add_command(label="User", command = changeUserWindow)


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
def readUsername():
    try:
        with open(filepath + "/userInfo.json", "r") as f:
            data = json.load(f)
            username.set(data.get("username", ""))
    except (FileNotFoundError, json.JSONDecodeError):
        username.set("")
       
def checkIfDone():
    
    try:
        solved, daily, debug_info = check_solved(username.get())
        if solved:
            dailyLabel.config(
                text=f"✓ Completed: {daily['title']}",
                fg="green"
            )

            emojiLabel.config(image=happyImg)
            emojiLabel.image = happyImg

        else:
            dailyLabel.config(
                text=f"✗ Not Completed: {daily['title']}",
                fg="red"
            )

            emojiLabel.config(image=sadImg)
            emojiLabel.image = sadImg

        print(debug_info)

    except Exception as e:
        dailyLabel.config(
            text=f"Error: {e}",
            fg="orange"
        )

    # Check again in 30 seconds
    root.after(30000, checkIfDone)

#Check if done button to force refresh
userButton = menu.add_command(label="Refresh", command = checkIfDone)


def main():
    readUsername()
    if username.get() == "":
        changeUserWindow()
    checkIfDone()
    root.mainloop()

if __name__ == "__main__":
    main()