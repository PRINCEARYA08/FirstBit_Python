#checkbutton
import tkinter as t



root = t.Tk()
root.geometry("800x400")




var1=t.IntVar()
var2=t.IntVar()

check=t.Checkbutton(
    root,
    text="Java",
    variable=var1
).pack()

check=t.Checkbutton(
    root,
    text="Python",
    variable=var2
).pack()

def show():
    print(var1.get())
    print(var2.get())

t.Button(
    root,
    text="Submit",
    command=show).pack()

root.mainloop()