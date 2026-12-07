#UsernameandPassword
"""This program reads a text file of usernames and passwordsthen uses a
 database to log in users."""
 
usernames = []
passwords = []
 
with open("usernamesAndPasswords-2 (1).text", mode = "r") as loginFile:
    for record in loginFile:
        username, password = record.split()
        usernames += [username]
        passwords += [password]
        
uname = str(input("Username:"))

if uname in usernames:
    passwordentry = str(input("Password:"))
    if passwordentry in passwords:
        if usernames.index(uname) == passwords.index(passwordentry):
            print("Login Successful")
        else:
            print("Invalid Password")
    
    else:
        print("Invalid Password")
        

elif uname not in usernames:
    print(f"{uname} not found.")
    

        
    
     

