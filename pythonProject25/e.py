from tkinter import *

def changerTexte():
    txt.config(text="Nouveau texte")

def ch(event):
    e.config(bg='yellow')

f=Tk()
txt=Label(text="Texte")
g=Button(text="Changer le texte",command=changerTexte)
txt.pack()
g.pack()

e=Entry(f,bg='red')
e.bind("<Button-1>",ch)
e.pack()
f.mainloop()