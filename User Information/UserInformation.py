#UserInformation
"""This program users information from a user and organizes it until the user
is finished entering"""

class UserInformation:
    """UserInformation class will be used to stor and print the entered
    first name, last name, Stret Adress, town, state, and email."""
    
    def __init__(self, UserFirstName, UserLastName, UserStreetAddress, UserTown, UserState, UserEmail):
        self.UserFirstName = UserFirstName
        self.UserLastName = UserLastName
        self.UserStreetAddress = UserStreetAddress
        self.UserTown = UserTown
        self.UserState = UserState
        self.UserEmail = UserEmail
        
        
    def DisplayName(self):
        self.UserFirstName = self.UserFirstName.upper()
        self.UserLastName = self.UserLastName.upper()
        print(f"{self.UserLastName}, {self.UserFirstName}")
            
    def DisplayAddress(self):
        self.UserStreetAddress = self.UserStreetAddress.upper()
        self.UserTown = self.UserTown.upper()
        self.UserState = self.UserState.upper()
        print(f"{self.UserStreetAddress}\n{self.UserTown},{self.UserState}")
            
decision = input("Enter STOP to end. Press any key + ENTER to continue.")
decision = decision.upper()
counter = 1
while decision != "STOP":
    UserFirstName = input("Enter your first name:")
    UserLastName = input("Enter your last name:")
    UserStreetAddress = input("Enter your street address:")
    UserTown = input("Enter your town:")
    UserState = input("Enter your state: ")
    UserEmail = input("Enter your Email:")
    user = UserInformation(UserFirstName, UserLastName, UserStreetAddress, UserTown, UserState, UserEmail)
    print(f"User {counter}")
    counter += 1 
    user.DisplayName()
    user.DisplayAddress()
    print(UserEmail)

    decision = input("Enter STOP to end. Press any key + ENTER to continue.")
    decision = decision.upper()

           