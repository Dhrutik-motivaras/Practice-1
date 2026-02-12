from tkinter import *
from tkinter import messagebox
window = Tk()
#l1 = Label(window,text="Hello",bg="Blue",fg="red").place(x=100,y=10)
#l1.place(X=100,Y=10)
#l2 = Label(window,text="Hello",bg="Orange",fg="green").place(x=100,y=30)
#l2.place(X=100,Y=50)
#e1 = Entry(window,fg="blue",bg="yellow").place(x=20,y=50)

window.geometry("700x400+500+200")
window.title("Login Form")
l1 = Label(window,text="Username",width="10").grid(x=0,y=1)
#l1.place(x=50,y=10)
e1 = Entry(window,fg="black",bg="white").grid(x=1,y=2)

l2 = Label(window,text="Password",width="10").grid(x=2,y=3)
#l2.place(x=50,y=10)
e2 = Entry(window,fg="black",bg="white").grid(x=3,y=4)
def click():
    messagebox.showinfo("Submitted")
def go():
    t=e1.get()
    messagebox.showinfo("title:",t)
btn1 = Button(window,text="Submit",activebackground="green").place(x=30,y=150)
window.mainloop()

#matplotlib program

#import matplotlib.pyplot as pt
#x = [1,2,3,4,5]
#y = [78,89,83,93,87]
#y1 = [87,80,75,90,87]
#pt.plot(x,y,label="Ajay",c="r",ls="--",lw=2)
#pt.plot(x,y1,label="Sanjay",c="b",ls=":",lw=2)
#pt.gridl("Semster")
#pt.ylabel("Percentage")
#pt.plot(x,y)
#pt.xlabel("X-axis")
#pt.ylabel("Y-axis")
#pt.title("My first graph")
#pt.legend()

"""x = [1,2,3,4,5,6,7,8,9,10]
y =[2,4,5,7,8,11,12,12]
y1 = [1,4,7,7,8,10,11,13,15,16]

pt.scatter(x,y,label="Star",c="blue",marker="*",s=30)
pt.scatter(x,y1,label="Plus",c="red",marker="+",s=30)
pt.scatter(y,y1,label="Star",c="green",marker="^",s=30)

pt.xlabel("X-axis")
pt.ylabel("Y-axis")
pt.legend()
pt.title("Scatter!!!!!!!!!!")
pt.show()"""



