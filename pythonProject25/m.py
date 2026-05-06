from tkinter import *

f2 = Tk()
f2.geometry("300x300")

t1 = Button(f2, text="1")
t2 = Button(f2, text="2")
t3 = Button(f2, text="3")
t4 = Button(f2, text="4")
t5 = Button(f2, text="5")
t6 = Button(f2, text="6")

t1.grid(column=0, row=0)
t2.grid(column=1, row=1)
t3.grid(column=2, row=2, sticky=W)
t4.grid(column=3, row=3)
t5.grid(column=4, row=4)
t6.grid(column=5, row=5, sticky=SE)

f2.mainloop()