#print("hello")
#from tkinter import *
#window = Tk()
#window.title("Welcome To Python Window")
#window.geometry("500x500+300+200")
#window.mainloop()

#List
'''a = [1,"hello",'hi',"Pyhton"]
print(a*2)'''

#Tuple
'''b = "hello",'hi',"Pyhton"
print(b)'''

#Dictionary
'''d={1:'Jimmy',2:'Alex',3:'john',4:'mike'}
print("1st name is "+d[1])
print("2nd name is "+d[4])
print(d)
print(d.keys())
print(d.values())'''

'''a = 10
b = 20
sum = a + b
print(sum)'''

#creating calculator using arithematic operetors
'''num1 = float(input("Enter first number:"))
operator = input("Enter operators(+,-,*,/,%):")
num2 = float(input("Enter second number:"))

if operator == '+':
    result = num1 + num2

elif operator == '-':
    result = num1 - num2

elif operator == '*':
    result = num1 * num2

elif operator == '/':
    if num2 !=0:
        result = num1 / num2
    else:
        result ="Error! Division By Zero "

elif operator =='%':
    result = num1 % num2

print(f"The result is :{result}")'''

'''from tkinter import *
from tkinter import ttk
root = Tk()
frm = ttk.Frame(root, padding=10)
frm.grid()
ttk.Label(frm, text="Hello World!").grid(column=0, row=0)
ttk.Button(frm, text="Quit", command=root.destroy).grid(column=1, row=0)
root.mainloop()'''

'''from tkinter import *
window = Tk()
window.geometry("500x500+500+200")
window.title("Pack() Method Example")
Frame1 = Frame(master=window,width=100,height = 100, bg="red")
Frame1.pack(side=LEFT,fill=Y)
Frame2 = Frame(master=window,width=100,height=100,bg="blue")
Frame2.pack(side=RIGHT,fill=Y)
Frame3 = Frame(master=window,width=100,height=100,bg="yellow")
Frame3.pack(fill=X)
Frame4 = Frame(master=window,width=100,height=100,bg="blue")
Frame4.pack(side=BOTTOM,fill=X)
window.mainloop()'''

#a,b = 10,5
#print(a+b)
#print(a-b)
#print(a*b)
#print(a/b)
#print(a%b)
#print(a==b)

'''x,y=True,False
print(x and y)
print(x or y)
print(not y)'''

"""
for i in range(5):
    #if  i == 3:
     #   break
    if i == 2:
        continue
    print(i)"""

'''def greet(name):
    print("Hello" + name)
greet("Alice")'''


'''def add(o,r):
    return o+r
result = add(5,3)
print(result)'''

'''s = " Hello, World! " 
print(s.upper())'''

'''String1 = "V.J.Modha College" 
print("Initial String: ")  
print(String1) 
print("\nFirst character of String is: ")  
print(String1[0]) 
print("Last character of String is: ")  
print(String1[-1])  '''

'''import random
A = "Red Light"
B = "Green Light"

player_move = input("Enter 'move' to run when it's Green Light:")
if random.choices([A,B]) == B:
    print("You moved at Green Light.You win!")
else:
    print("Oops! You moved at Red Light.You're eliminated!")'''

'''rows = 5
for i in range(1,rows + 1):
    print("*" * i)'''

'''import time
import os

# List of star patterns to animate
patterns = [
    "  *  \n     \n     \n     \n     ",
    "  *  \n *** \n     \n     \n     ",
    "  *  \n *** \n*\n     \n     ",
    "  *  \n *** \n*\n *** \n  *  ",
    "  *  \n *** \n*\n *** \n  *  "
]
import time
import os

# List of star patterns to animate
patterns = [
    "  *  \n     \n     \n     \n     ",
    "  *  \n *** \n     \n     \n     ",
    "  *  \n *** \n*\n     \n     ",
    "  *  \n *** \n*\n *** \n  *  ",
    "  *  \n *** \n*\n *** \n  *  "
]

# Animation loop
while True:
    for pattern in patterns + patterns[::-1]:  # Expanding and shrinking effect
        os.system("cls" if os.name == "nt" else "clear")  # Clear screen
        print(pattern)
        time.sleep(0.3)  # Pause between frames'''

'''a = [1,3,4,'hello']
for x in a:
    print(x)'''


'''x = 10
z = 20 
y = 14
z-=x #z=z-x
z*=y
print(x,z,y)
print(z)
print(z)'''

# Input Fuction
'''print('Enter your name:')            
x = input()
print('Hello, ' + x)'''


'''print("Enter Full detail:")
print("Enter Your Fullname:")  
a = input() #Fullname

print("Enter Your Lastname:") 
b = input() #Lastname

print("Enter Your Address:")      
c = input() #Address

print("Enter Your Mobile Number:")
d = input() #Mobile

print("Enter Your Current Stream Name:")
e = input() #Stream

print("Enter Your Current College Name:")
f = input() #College

print('Your Fullname is: \n ' + a)
print('Your Lastname is: \n  ' + b)
print('Your Address is: \n ' + c)
print('Your Mobile Number is: \n ' + d)
print('Your Current Stream Name is: \n ' + e)
print('Your Current College Name is: \n ' + f)

print("Thanks for submit your feedback..!")'''



#conditonal statement
#if,elif,else

'''a = 20
b = 20
if a == b:
    print("same number")
else:
    print("not same number")'''


'''wel = " welcome you can vote to your politician party "
dg = "and you are under 15 age group.So you can't vote"
inv = "please enter numbers for calculate your valide voting age"

no = (float(input("Enter the age and input must be number ")))

#if no <= 18:
#    print("Your are under 18  and not eligible to vote")
if no >= 18:
    print("Your are eligible to vote" + wel)
elif no <= 15 or no <= 10 :
    print ("Sorry!,you are 15 " + dg)
else:
    print("Invalid input " + inv)
print("Thanks.......!")'''


#Loops
'''fruits = ['Apple','Banana','Cherry','Pineapple','watemelon','Mango','Dragon fruits','kiwi']
#print(fruits)
for x in fruits:
    print(x)'''

'''fruits = ['Apple','Banana','Cherry']
for x in fruits:
    print(x)'''


#get input from user of either fruits or vegetables and print the output according to to user requirement. 
'''fruits = ['Apple', 'Banana', 'Cherry', 'Pineapple', 'Watermelon', 'Mango', 'Dragon fruit', 'Kiwi']
vegetables = ['Potato', 'Carrot', 'Spinach', 'Broccoli', 'Onion', 'Cucumber', 'Kale', 'Peas']

# Get user input
ch = input("Enter your choice: either 'fruits' or 'vegetables': ")

# Check the input and print the appropriate list
if ch == 'fruits':
    for x in fruits:
        print("You chose fruit: " + x)
if ch == 'fruits':
    for x in fruits:
        print("You chose fruit: " + x)
elif ch == 'vegetables':
    for y in vegetables:
        print("You chose vegetable: " + y)
else:
    print("Sorry! We couldn't find your input list.")'''

#while loop
'''i = 1
while i <= 15:
    print(i ,end=' ')
    i+=1'''


'''data = [] #list to store data
while True: #taking input from the user
    item = input("Enter data(type 'stop' to end):")
    if item.lower() == 'stop':
        break
    data.append(item)

#displaying the stored data using a while loop
print("\n Stored Data:")
i  = 0
while i < len(data):
    print(f"{i = 1}.{data[i]}")
    i += 1'''

'''def hello():
    print('Hello, This is the first def function calling')
hello()
hello()'''

#defining the function
'''def func (name):
    print("Hi ",name)
#calling the function
func("BCA_5")'''

#immutable object
'''string = "BCA"
def test(string): 
    string = "BCA Sem_5"
print("Inside Function:", string) 
test(string) 
print("Outside Function:", string)'''

#mutable object
'''def add_more(list1):
    list1.append(50)
    print("Inside Function:",list1)
mylist = [10,20,30,40]
add_more(mylist)
print("Outside Function:",mylist)'''

del "a"
a = "Hello"
print(a)

"""aa = ("hello ji bye bye ji")
print(aa)"""

