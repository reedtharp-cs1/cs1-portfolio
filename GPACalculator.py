#GPACalculator.py

"""This program takes the name of the course, the amount of credits, and grade
and calculates the students GPA."""

class Course:
    
    def __init__(self, name, credit, grade):
        self.name = name.upper()
        self.credit = credit
        self.grade = grade.upper()
        
    @property
    def credit(self):
        return self._credit
    @credit.setter
    def credit(self, credit):
        if not credit >= 0:
            raise ValueError("Credits must be positive integer")
        self._credit = credit
    
    @property
    def grade(self):
        return self._grade
    @grade.setter
    def grade(self, grade):
        if not (grade == "A" or grade == "B" or grade == "C" or grade == "D" or grade == "F"):
            raise ValueError("Grade must be a valid letter grade.")
        self._grade = grade.upper()
        
       
        
    def __repr__(self):
        return (f"{self.name}, {self.grade}, {self.credit}")
    def getpoints(self):
        if self.grade == "A":
             points = 4 * self.credit
             return points
        if self.grade == "B":
             points = 3 * self.credit
             return points
        if self.grade == "C":
            points = 2 * self.credit
            return points
        if self.grade == "D":
            points = 1 * self.credit
            return points
        if self.grade == "F":
            points = 0 * self.credit
            return points
        

def calc_GPA(points, credit):
    GPA = t_points / t_credit
    print(f"Your GPA is {GPA:.3f}")
    
coursenum = int(input("How many courses did you take?"))
if not coursenum >= 0:
    raise ValueError("Enter a positive interger!")
    
counter = 1

gradesList = []

t_points = 0
t_credit = 0
for i in range(coursenum):
    name = input(f"What is the name of your course {counter}?").upper()
    grade = input("What grade did you get?").upper()
    credit = int(input(f"How many credits is course {counter}?"))
    course = Course(name, credit, grade)
    gradesList += [grade]
    t_credit += credit
    points = course.getpoints()
    t_points += points
    counter += 1
    print(f"{name}, {grade}, {credit}")
gradesList.sort()
print("Your grades in order are:")
for grades in gradesList:
    print(grades.upper())
    
calc_GPA(points, credit)

    

        
        
        
        