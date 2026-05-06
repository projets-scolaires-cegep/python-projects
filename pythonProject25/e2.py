from tkinter import *

def changerTexte():
    txt.config(text="Nouveau texte")

def ch(event):
    e.config(bg='yellow')
    h.config(bg='yellow')
def ch1(event):
    e.config(bg='white')
    h.config(bg='white')

f=Tk()
txt=Label(text="Texte")
g=Button(text="Changer le texte",command=changerTexte)
txt.pack()
g.pack()

e=Entry(f,bg='red')
e.bind("<Enter>",ch)
e.bind("<Leave>",ch1)
e.pack()

h=Entry(f,bg='blue')
h.bind("<Enter>",ch)
h.bind("<Leave>",ch1)
h.pack()


f.mainloop()