from tkinter import *

def exemple():
    print("code Tkinter terminé")

def a():
    f2 = Toplevel()
    s = w1.get()
    t2 = Label(f2, text=s)
    t2.pack()

###
fe = Tk()

t1 = Label(fe, text='1234567890', fg='green')
t1.pack()

m1 = Button(fe, text='Lire', command=a)
m1.pack()

w1 = Entry(fe, width=30)
w1.pack()

########
def r():
    print(va.get())

va = BooleanVar()
d = Checkbutton(fe, text='yep', variable=va)
btn_check = Button(fe, text='Valider', command=r)

d.pack()
btn_check.pack()

########
def g():
    print(l.get())

l = StringVar()
rd = Radiobutton(fe, text="A", variable=l, value="A")
r2 = Radiobutton(fe, text="C", variable=l, value="C")
btn_radio = Button(fe, text='Valider', command=g)

rd.pack()
r2.pack()
btn_radio.pack()

########
def t():
    for i in la.curselection():
        print(i)

la = Listbox(fe)
la.insert(END, "l")
la.insert(END, "i")
la.insert(END, "s")
la.insert(END, "t")
la.insert(END, "e")

btn_list = Button(fe, text="Valider", command=t)

la.pack()
btn_list.pack()

########
def h():
    choix = wo.get()
    print(choix)

liste = [1,1,2,3,5,8,13,21]
wo = StringVar()
wo.set(liste[0])

om = OptionMenu(fe, wo, *liste)
om.pack()

btn_option = Button(fe, text="Valider", command=h)
btn_option.pack()

fe.mainloop()
exemple()