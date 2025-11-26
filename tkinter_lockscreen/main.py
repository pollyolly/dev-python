import keyboard
import tkinter as tk
from tkinter import messagebox

class LockScreen:
    def __init__(self, master):
        self.master = master
        master.title("Lock Screen")

        # Make the window full-screen and borderless
        master.overrideredirect(True)
        master.attributes('-fullscreen', True) #lockscreen
        master.attributes('-topmost', True) #lockscreen
        master.resizable(0,0) #remove resize
        master.grab_set() #lockscreen
        master.overrideredirect(True) #remove window decorationn
        master.focus_set()
        master.protocol("WM_DELETE_WINDOW", self.on_closing) # Prevent closing without login
        #master.withdraw()
        #master.geometry("{}x{}+0+0".format(master.winfo_screenwidth(), master.winfo_screenheight()))
        #master.state("zoomed")

        # Create a frame for content
        self.frame = tk.Frame(master, bg="black")
        self.frame.pack(fill="both", expand=True)

        # Add a label for instructions
        self.label = tk.Label(self.frame, text="Enter Password to Unlock", bg="black", fg="white", font=("Arial", 24))
        self.label.pack(pady=50)

        # Add password entry
        self.password_entry = tk.Entry(self.frame, show="*", font=("Arial", 18))
        self.password_entry.pack(pady=10)
        self.password_entry.focus_set() # Focus on entry field

        # Add unlock button
        self.unlock_button = tk.Button(self.frame, text="Unlock", command=self.check_password, font=("Arial", 16))
        self.unlock_button.pack(pady=20)

        # Bind Return key to check_password
        self.password_entry.bind("<Return>", lambda event: self.check_password())

        # Error message label
        self.error_label = tk.Label(self.frame, text="", bg="black", fg="red", font=("Arial", 14))
        self.error_label.pack()

    def check_password(self):
        correct_password = "1234" # Replace with your actual password
        if self.password_entry.get() == correct_password:
            self.master.destroy() # Close the lock screen
        else:
            self.error_label.config(text="Incorrect Password. Try Again.")
            self.password_entry.delete(0, tk.END) # Clear entry field
    def on_closing(self):
        messagebox.showwarning("Warning", "Please eneter the correct password!")
if __name__ == "__main__":
    root = tk.Tk()
    #Replace Desktop Menubar (Hide Menubar)
    menubar = tk.Menu(root)
    file_menu = tk.Menu(menubar, tearoff=0)
    file_menu.add_command(label="Exit", command=root.quit)
    #menubar.add_cascade(label="File", menu=file_menu)
    root.config(menu=menubar)
    #root.config(menu="")
    keyboard.block_key('space')
    lock_screen = LockScreen(root)
    
    root.mainloop()
