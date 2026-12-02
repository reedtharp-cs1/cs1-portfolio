#approximationofpi.py
"""This program prompts the user for an error tolerance called error.
It will find the minimum number of terms required to get an approximation
 of pi accurate within our error tolerance"""
print("We are finding the minimun number of terms needed to get an approximation of pi within our error tolerance")
k = 1
pi = 3.14159265
error_tolerance = float(input("Input your error tolerance: "))

print("Number of terms \t Pi Approximation")
pi_approx = 0
counter = 1 

while abs(pi - pi_approx) >= error_tolerance:
    pi_approx = ((4*(-1)**(k+1)))/((2*k)-1) + pi_approx
    
    print(counter,"\t\t\t\t\t",pi_approx)
    counter += 1
    k += 1

print(f"After {counter - 1} terms, pi is appproximately {pi_approx}")
print(f"Our error is {abs(pi-pi_approx)}, which is less than or equal to {error_tolerance}")


