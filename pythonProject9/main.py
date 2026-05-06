import tkinter
from tkinter import *
root = Tk()
txt = Label(root, text = "vendredi", fg = "tomato")
txt.pack()

def salut():
    print("a")
    print(prenomtxt.get())
    prenomtxt.set("baba booey")
    if varint.get() == 1: #ne pas oublier get
        print("Vous parlez français")
    else:
        print("Vous parlez une autre langue")

    if radiovar.get() == "rouge":
        print("rouge")
    elif radiovar.get()== "bleu":
        print("bleu")
    else:
        print("vert")

prenomtxt = StringVar()
lignetxt = Entry(root, textvariable = prenomtxt, width = 20, fg = "blue")
lignetxt.pack()

btn = Button(root, text = "Message", fg = "green", command = salut)
btn2 = Button(root, text = "Quitter", fg = "blue", command = root.destroy)
btn.pack()
btn2.pack()

varint= IntVar()
btnbox= Checkbutton(root, variable = varint, text = "Français", fg = "purple")
btnbox.pack()

radiovar = StringVar()
btnradio1 = Radiobutton(root, variable = radiovar, text = "Rouge", value = "rouge")
btnradio2 = Radiobutton(root, variable = radiovar, text = "Vert", value = "vert")
btnradio3 = Radiobutton(root, variable = radiovar, text = "Bleu", value = "bleu")
btnradio1.pack()
btnradio2.pack()
btnradio3.pack()

liste = ["lait", "fraise", "lait-fraise"]
produit = tkinter.StringVar(root)
produit.set("Liste de gin")
droplist = OptionMenu(root,produit,*liste)
droplist.pack()

root.mainloop()




