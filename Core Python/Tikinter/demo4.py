#radiobutton
import tkinter as t

root = t.Tk()
root.geometry("800x400")

gender = t.StringVar()
t.Radiobutton(root,text="Male", value="male",variable=gender).pack()

t.Radiobutton(root,text="Female", value="female",variable=gender).pack()

t.Radiobutton(root,text="Other", value="other",variable=gender).pack()

def show():
    print(gender.get())
t.Button(root,text="Show",command=show).pack()
root.mainloop()