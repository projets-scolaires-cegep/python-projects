from tkinter import *
from random import randint

def afficheNombre(event):
    i=randint(0,100)
    txt.delete(0,END)
    txt.insert(0,str(i))

fenetre=Tk()
txt=Entry(fenetre)
txt.bind("<Button-1>",afficheNombre)
txt.pack()
fenetre.mainloop()