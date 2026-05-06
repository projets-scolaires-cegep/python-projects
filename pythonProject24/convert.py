from tkinter import *

def y():
    m.delete(0, END)
    try:
        get = float(q.get())
    except ValueError:
        m.insert(END, "Entrez un nombre valide")
        return

    get2 = e.get()
    res = 0
    if get2 == "C":
        res = (get * (9/5)) + 32
    elif get2 == "F":
        res = (get - 32) * (5/9)
    else:
        m.insert(END, "Sélectionnez une des options")
        return

    m.insert(END, res)

def x():
    m.delete(0, END)
    q.delete(0, END)

tk = Tk()
tk.title("Convertissez")

q = Entry(tk, width=30)
q.pack()

w = Label(tk, text="degrés")
w.pack()

e = StringVar()
rd = Radiobutton(tk, text="Celsius à Fahrenheit", variable=e, value="C")
rd1 = Radiobutton(tk, text="Fahrenheit à Celsius", variable=e, value="F")
rd.pack()
rd1.pack()

t = Button(tk, text="Calculer", command=y)
t.pack()

m = Entry(tk, width=30)
m.pack()

t1 = Button(tk, text="Réinitialiser", command=x)
t1.pack()

tk.mainloop()