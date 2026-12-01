import json
import tkinter as tk


#Main window
root = tk.Tk()
root.geometry("600x400")
root.title("LeetCode or DIE")


#Function to open window for changing username
def changeUserWindow():
    userWindow = tk.Toplevel(root)
    userWindow.geometry("300x100")
    userWindow.title("Login")
    userLabel = tk.Label(userWindow, text="Enter LeetCode Username:").pack()
    userEntry = tk.Entry(userWindow).pack()
    userSaveButton = tk.Button(userWindow, text="Save").pack()


#Function to start app blocking until daily is completed
#def startButton():

# Top menu buttons
menu = tk.Menu(root)
root.config(menu=menu)
startButton = menu.add_command(label="Start", command = None)
userButton = menu.add_command(label="User", command = changeUserWindow)


dailyLabel = tk.Label(root, text="Daily Problem Completed?", font=("Arial", 24, "bold")).pack()


root.mainloop()