from tkinter import *
import random

f = Tk()

Button(f, text='Sortir', command=f.destroy).pack()
Button(f, text='Partir', command=f.destroy).pack()

Label(f, text='Devinez entre 1-10 inclusivement', fg='green').pack()
e = Entry(f, width=50)
e.pack()

def d():
    f2 = Toplevel(f)
    try:
        a = int(e.get())
    except ValueError:
        Label(f2, text="Entrez un nombre valide").pack()
        return

    c = random.randint(1, 10)
    if a == c:
        Label(f2, text="Oui").pack()
    else:
        Label(f2, text="Non").pack()

Button(f, text='confirmer', command=d).pack()

Label(f, text='Je ne sais pas', fg='yellow').pack()

f.mainloop()