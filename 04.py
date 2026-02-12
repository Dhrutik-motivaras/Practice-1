'''print("hello")
import file1
a = input("Enter the name:")
file1.displayMsg(a)'''
f = open("new1.txt","r")
'''if f:
    print("File is opened successfully")'''


#Reading content from file
'''content = f.read() 
print(content) 
f.close()'''

#Writing the file
'''f = open("new1.txt","w")
f.write("Hello this the python file in which we write some new content....!")
f.close()'''

#Reading file position
'''f = open("new1.txt","r")
f.seek(3)
print(f.tell())
f.close()'''


'''print("Enter your name")
x = input()
print("Your name in "+ x)'''


#Static password program 1

'''username = ["u11","u12","u13"]
passwd = 123

print(" Welcome ")
ent_username = input(" Enter your Username ")
ent_passwd = input(" Enter your Password ")'''

#if ent_username in username == 'u11' or 'u12' or 'u13' and ent_passwd in passwd == 123:
#if ent_username in username and ent_passwd == passwd:
#if ent_username in username and (ent_username == 'u11' or ent_username == 'u12' or ent_username == 'u13'):
 #   print("You can Access now")
'''elif ent_username not in username != 'u11' or 'u12' or 'u13' and ent_passwd in passwd != 123:
    print("Username and password is invalid")
else:
    print("Something went to wrong")'''

#Static password program 2

'''username = ["u11","u12","u13"]
passwd = 123

print(" Welcome ")
ent_username = input(" Enter your Username ")
ent_passwd = input(" Enter your Password ")

if ent_username in username and (ent_username == 'u11' or ent_username == 'u12' or ent_username == 'u13'):
    print("You can access now")   
elif ent_username not in username: # If username is NOT in the list
    print("Invalid Username")
elif ent_passwd not in passwd  : # If password does NOT match (and username was valid)
    print("Invalid Password")
else: # This 'else' would theoretically catch anything else, though less likely with this logic
    print("An unknown error occurred.")'''





