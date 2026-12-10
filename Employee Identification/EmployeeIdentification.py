#EmployeeIdentification.py
"""This program takes the Name, Identification, birthdate, sick days, and
vacation days and prints the employee's information in an organized fashion.
"""

class Employee:
    def __init__ (self, Name, ID, month, day, year, Sday, Vday):
        self.Name = Name
        self.ID = ID
        self.month = month
        self.day = day
        self.year = year
        self.Sday = Sday
        self.Vday = Vday
        
    def __repr__(self):
        return(f"{self.Name}, {self.ID}, {self.month}/{self.day}/{self.year}, {self.Sday} sick days, {self.Vday} vacation days")
    
    @property
    def month(self):
        return self._month
    @month.setter
    def month(self, month):
        if not(1 <= month <= 12):
            raise ValueError("Month must be 1-12")
        self._month = month
        
    @property
    def day(self):
        return self._day
    @day.setter
    def day(self, month):
        if not(1 <= day <= 31):
            raise ValueError("Day must be 1-31")
        self._day = day
        
        
    @property
    def year(self):
        return self._year
    @year.setter
    def year(self, year):
        if not(1900 <= year):
            raise ValueError("Year must be above 1900")
        self._year = year
        
        
    @property
    def Sday(self):
        return self._Sday
    @Sday.setter
    def Sday(self, Sday):
        if not(Sday >= 0):
            raise ValueError("Sick days can't be negative.")
        self._Sday = Sday
    @property
    def Vday(self):
        return self._Vday
    @Vday.setter
    def Vday(self, Vday):
        if not(Vday >= 0):
            raise ValueError("Vacation days can't be negative.")
        self._Vday = Vday
    
    
    def sday_used(self, Sday):
        Sday = Sday - 1
        return Sday
    
    
    def vday_use(self, Vday):
        Vday = Vday - 1
        return Vday
    
Name = "John Smith"
ID = 12345
month = 3
day = 15
year = 1990
Sday = 8
Vday = 10
emp1 = Employee(Name, ID, month, day, year, Sday, Vday)
print(emp1)

Name = "Sarah Smith"
ID = 67891
month = 9
day = 4
year = 1991
Sday = 3
Vday = 5
emp2 = Employee(Name, ID, month, day, year, Sday, Vday)
print(emp2)

Name = "Jill Summers"
ID = 23456
month = 1
day = 19
year = 1982
Sday = 4
Vday = 18
emp3 = Employee(Name, ID, month, day, year, Sday, Vday)
print(emp3)






        
            
    
    
    
            