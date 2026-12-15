import tkinter as t

root = t.Tk()
root.geometry("800x400")

# lb1=t.Label(root,text="FIrst app",
#        bg="yellow" ,fg="Red",
#        font=("Comic Sans MS",25))
# lb1.pack()

# t.Label(root,text="Top",bg="yellow" ,fg="Red", font=("Comic Sans MS",25)).pack(side="top")
# t.Label(root,text="Bottom",bg="yellow" ,fg="Blue", font=("Comic Sans MS",25)).pack(side="bottom")
# t.Label(root,text="left",bg="yellow" ,fg="Red", font=("Comic Sans MS",25)).pack(side="left")
# t.Label(root,text="right",bg="yellow" ,fg="Blue", font=("Comic Sans MS",25)).pack(side="right")



e=t.Entry(root,bg="yellow" ,fg="Red", font=("Comic Sans MS",25))
e.pack()
def show():
    data=e.get()
    print(data)
# b=t.Button(root,text="Click Me",bg="yellow" ,fg="Red", font=("Comic Sans MS",25),command=show)
b=t.Button(root,text="Submit", command=show)
b.pack()
    #print("Due to the button click")

root.mainloop()