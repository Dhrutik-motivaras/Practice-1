'''import mysql.connector 
mydb = mysql.connector.connect(host='localhost',user='root',password='',database='std')
mycursor = mydb.cursor()
#mycursor.execute("CREATE TABLE std_bca(std_id INTEGER(3) AUTO_INCREMENT PRIMARY KEY,std_name VARCHAR(20),std_stream VARCHAR(10),std_phone(10))")
#sql = "DROP TABLE std_bca"

sql = "INSERT INTO std_bca(std_id,std_name,std_stream,std_phone)VALUES(%S,%S,%S,%S)"
val=(1,"Raj","BCA",8849091666)
mycursor.execute(sql,val)
mydb.commit()
print(mycursor.rowcount,"Record Inserted Successfully")'''

'''import sqlite3
from tabulate import tabulate
conn = sqlite3.connect("College2025.db") #Database Name
cursor = conn.cursor()'''
#Query for table create
#conn.execute("CREATE TABLE Student2025(Roll_No INTEGER PRIMARY KEY,Name TEXT,Stream TEXT)")
#conn.execute = mydb.cursor()
#sql = "INSERT INTO Student2025(Roll_No,Name,Stream)VALUES(%S,%S,%S)"
#val=(1,"Om","BCA")

#Query for data insert into table
'''conn.execute("INSERT INTO Student2025 values(6,'keval','BCA')")
conn.commit()
print(" Data Inserted successfully ! ")

conn.execute("INSERT INTO Student2025 values(7,'Parth','M.com')")
conn.commit()
print(" Data Inserted successfully ! ")


conn.execute("INSERT INTO Student2025 values(8,'Som','BBA')")
conn.commit()
print(" Data Inserted successfully ! ")'''

#Query for data show 
'''cursor=conn.execute("select * from student2025")
myresult = cursor.fetchall()
for i in myresult:
    print(i)

print("\n Your Inserted data ^^^^^, \n Thank You ")'''

#select code in tabulate format
'''cursor.execute("SELECT * FROM student2025")
myresult = cursor.fetchall()

# Get column names
columns = [desc[0] for desc in cursor.description]

# Close connection
conn.close()

# Print data in tabular format
print(tabulate(myresult, headers=columns, tablefmt="fancy_grid"))

print("\nYour Inserted Data ^^^^^\nThank You!")'''

#Update query 
'''conn.execute("Update Student2025 set Name='Jay' where Roll_No=4")
conn.execute("Update Student2025 set Name='Utsav' where Roll_No=5")
conn.commit()
print("Your data is updated")'''

'''da = [1,2,3,4,5,6,7,8,9.99,10.00,'hello','hi',"bye bye"]
for x in da:
    print(x)'''

#Accessing value in strings
'''var1 = "Hello world"
var2 = 'Python programming'
var3 = "java"
var4 = "CLanguage"
print(var1[0])
print(var2[1:5])
print(var3[:2])
print(var4[4:])'''

#Updating string
"""var5 = "Hello Java"
print1 = ("Updating string :-",var5[:6]+'Python')
print(print1)"""

#Formatting string : Defualt order
'''string1 = "{} {} {}".format('Geeks','For','Life')
print("Print string in default order: ")
print(string1)'''

#Positional formatting
'''string1 = "{1} {0} {2}".format('Geeks','For','Life')
prinitiot("Print string postional formatting")
print(string1)'''

#Keyword formatting
'''string1 = "{l} {f} {g}".format(g = 'Geeks',f = 'For',l = 'Life')
print("Print string postional formatting")
print(string1)'''

#Example of default formatting string 
'''string2  = "{} {} {}".format('Turbo','Nitro','Fuel')
print("Print string in default order: ")
print(string2)'''

#Example of positional formatting
'''string2  = "{2} {1} {0}".format('Turbo','Nitro','Fuel')
print("Print string in default order: ")
print(string2)'''

#Example of keyword formatting
'''string2  = "{n} {f} {t}".format(t = 'Turbo',n = 'Nitro',f = 'Fuel')
print("Print string in default order: ")
print(string2)'''

AA = 10
BB = 20
CC = AA + BB
print(AA + BB)
