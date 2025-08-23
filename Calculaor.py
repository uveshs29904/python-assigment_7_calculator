from tkinter import *


window=Tk()

window.geometry("900x900")

window.title("Calculator")
window.config(bg="Black")



lbl=Label(window, text="Calculator Using Tkinker",border=5, fg="Limegreen", bg="Black",font=("Arial",30,"bold"))
lbl.place(x=300, y=50)
entry=Entry(window,width=60, bg="black", fg="Limegreen",borderwidth=5)
entry.place(x=300, y=120)
def prt(num):
    result= entry.get()
    entry.delete(0,END)
    entry.insert(0,str(result)+str(num))


b=Button(window,text="1",width=10,height=3, bg="black", fg="Limegreen",command=lambda:prt(1))
b.place(x=300, y=150)

b=Button(window,text="2",width=10,height=3, bg="black", fg="Limegreen",command=lambda:prt(2))
b.place(x=400, y=150)

b=Button(window,text="3",width=10,height=3, bg="black", fg="Limegreen",command=lambda:prt(3))
b.place(x=500, y=150)

def add():
    n1=entry.get()
    global i
    global j
    j="addition"
    i=int(n1)
    entry.delete(0,END)

b=Button(window,text="+",width=10,height=3, bg="black", fg="Limegreen",command=add)
b.place(x=600, y=150)

b=Button(window,text="4",width=10,height=3, bg="black", fg="Limegreen",command=lambda:prt(4))
b.place(x=300, y=250)

b=Button(window,text="5",width=10,height=3, bg="black", fg="Limegreen",command=lambda:prt(5))
b.place(x=400, y=250)

b=Button(window,text="6",width=10,height=3, bg="black", fg="Limegreen",command=lambda:prt(6))
b.place(x=500, y=250)

def sub():
    n1=entry.get()
    global i
    global j
    j = "substraction"
    i=int(n1)
    entry.delete(0,END)
b=Button(window,text="-",width=10,height=3, bg="black", fg="Limegreen",command=sub)
b.place(x=600, y=250)

b=Button(window,text="7",width=10,height=3, bg="black", fg="Limegreen",command=lambda:prt(7))
b.place(x=300, y=350)

b=Button(window,text="8",width=10,height=3, bg="black", fg="Limegreen",command=lambda:prt(8))
b.place(x=400, y=350)

b=Button(window,text="9",width=10,height=3, bg="black", fg="Limegreen",command=lambda:prt(9))
b.place(x=500, y=350)

def mul():
    n1=entry.get()
    global i
    global j
    j = "multiplication"
    i=int(n1)
    entry.delete(0,END)
b=Button(window,text="*",width=10,height=3, bg="black", fg="Limegreen",command=mul)
b.place(x=600, y=350)
def back():
    n1=entry.get()
    entry.delete(0,END)
    entry.insert(0,n1[:-1])
b=Button(window,text="Backspace",width=10,height=3, bg="black", fg="Limegreen",command=back)
b.place(x=300, y=450)

b=Button(window,text="0",width=10,height=3, bg="black", fg="Limegreen",command=lambda:prt(0))
b.place(x=400, y=450)
def clear():
    entry.delete(0,END)
b=Button(window,text="Clear",width=10,height=3, bg="black", fg="Limegreen",command=clear)
b.place(x=500, y=450)

def div():
    n1=entry.get()
    global i
    global j
    j = "divison"
    i=int(n1)
    entry.delete(0,END)
b=Button(window,text="/",width=10,height=3, bg="black", fg="Limegreen",command=div)
b.place(x=600, y=450)

def equal():
    n2=entry.get()
    entry.delete(0,END)
    if j=="addition":
        entry.insert(0,i+int(n2))
    elif j=="substraction":
        entry.insert(0,i-int(n2))
    elif j=="multiplication":
        entry.insert(0,i*int(n2))
    elif j=="divison":
        entry.insert(0,i/int(n2))


b=Button(window,text="=",width=10,height=3, bg="black", fg="Limegreen",command=equal)
b.place(x=400, y=550)


window.mainloop()
