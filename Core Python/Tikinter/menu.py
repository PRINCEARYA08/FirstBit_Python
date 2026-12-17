import tkinter as t

root = t.Tk()
root.geometry("500x300")
root.title("Menu Example")

# Create main menu bar
m = t.Menu(root)

# Create File menu
fmenu = t.Menu(m, tearoff=0)

# Functions
def new_file():
    print("New File Created")

def open_file():
    print("Opening File")

def exit_app():
    root.destroy()

# Add options
fmenu.add_command(label="New", command=new_file)
fmenu.add_command(label="Open", command=open_file)

fmenu.add_separator()

fmenu.add_command(label="Exit", command=exit_app)

# Attach File menu to main menu
m.add_cascade(label="File", menu=fmenu)

# Display menu bar
root.config(menu=m)

root.mainloop()