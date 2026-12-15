import tkinter as t
root = t.Tk()
root.title("This is my first GUI")
root.geometry("800x400")
lb1 = t.Label(root, text="Hello World", font=("Arial", 20), bg="blue", fg="white")
lb1.pack()
root.mainloop()