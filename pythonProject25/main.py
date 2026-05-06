from tkinter import *
from random import *

def afficheAlt(event):
    txt.delete(0,END)
    txt.insert(0,"ALT-X!")
    s="abcdefghijklmnopqrstuvwxyz"
    a = randint(0, 25)
    txt.insert(END, " " + s[a])

def afficheCtrl(event):
    txt.delete(0,END)
    txt.insert(0,"CTRL-K!")
    s = "abcdefghijklmnopqrstuvwxyz"
    a=randint(0, 25)
    txt.insert(END," "+s[a])

f = Tk()

txt = Entry(f)
txt.bind("<Alt-x>",afficheAlt)
txt.bind("<Control-k>",afficheCtrl)
txt.pack()

########################

def afficheNombre(event):
    t = event.widget
    t.delete(0,END)
    t.insert(0,str(randint(111111,999999)))

fe = Toplevel(f)

txt1 = Entry(fe)
txt1.bind("<Button-1>",afficheNombre)
txt1.pack()

txt2 = Entry(fe)
txt2.bind("<Button-1>",afficheNombre)
txt2.pack()

f.mainloop()