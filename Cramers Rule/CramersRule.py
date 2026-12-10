#cramersRule.py



"""This program uses Cramer's Rule to solve the determinant of a 3x3 array.
It will find the solution to the three different variables is it is a unique solution.
If determinant is zero, there is no unique solution."""


def det3(mat):
    det = (mat[0][0] * ((mat[1][1] * mat[2][2]) - (mat[2][1] * mat[1][2]))) - (mat[1][0] * ((mat[0][1] * mat[2][2]) - (mat[2][1] * mat[0][2]))) + (mat[2][0] * ((mat[0][1] * mat[1][2]) - (mat[1][1] * mat[0][2])))                                                                                                                                                       
                                                                                                                                                       
    return det

print()
print("""This program uses Cramer's Rule to solve a linear system. Enter eaach of 3
linear equations as four integers separated by a space. For example, x - 2y+ 3z =4
should be entered as 1 -2 3 4.""")
row00, row01, row02, row03 = input("Enter equation 1:").split()
row10, row11, row12, row13, = input("Enter equation 2:").split()
row20, row21, row22, row23 = input("Enter equation 3:").split()

row00 = float(row00)
row01 = float(row01)
row02 = float(row02)
row03 = float(row03)

row10 = float(row10)
row11 = float(row11)
row12 = float(row12)
row13 = float(row13)

row20 = float(row20)
row21 = float(row21)
row22 = float(row22)
row23 = float(row23)

mat = [[row00, row01, row02, row03],
       [row10, row11, row12, row13],
       [row20, row21, row22, row23]]

x = [[row03, row01, row02],
     [row13, row11, row12],
     [row23, row21, row22]]
y = [[row00, row03, row02],
    [row10, row13, row12],
    [row20, row23, row22]]       

z = [[row00, row01, row03],
     [row10, row11, row13],
     [row20, row21, row23]]

print()

det_mat = det3(mat)

if det_mat != 0:
    detx = det3(x)
    dety = det3(y)
    detz = det3(z)
    print(f" The system has a unique solution ({detx / det_mat}, {dety / det_mat}, {detz / det_mat})")
    
else:
    print("The system does not have a unique solution because the determinant is 0")
                                                                                                                                                       
                                                                                                                                                       
                                                                                                                                                       
                                                                                                                                                      
                                                                                                                                                       
