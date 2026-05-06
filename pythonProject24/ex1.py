from tkinter import *

def o():
    d=w.get()
    s.delete(0,END)
    if d == True:
        s.insert(0,"Coché")
    else:
        s.insert(0, "Décoché")

g=Tk()

w=BooleanVar()
a=Checkbutton(g,text='Activer',variable=w)
a.pack()

s=Entry(g,width=20)
s.pack()

c=Button(g,text='Afficher',command=o)
c.pack()
g.mainloop()