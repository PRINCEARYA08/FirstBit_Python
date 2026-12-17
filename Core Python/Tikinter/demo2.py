import tkinter as t



root = t.Tk()
root.geometry("800x400")


t.Label(root,text="Grid1,1").grid(row=1,column=1)
t.Label(root,text="Grid1,2").grid(row=1,column=2)
t.Label(root,text="Grid1,3").grid(row=1,column=3)

root.mainloop()
# var=t.IntVar()
# check=t.Checkbutton(
# root,text="I agree",variable=var
# )