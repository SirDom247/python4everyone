# This is my first python file created on December 2, 2026.
## A python program to solve a quadratic equation using the formula h = b**2 - 4*a*c

a = 2
b = -5
c = 6
descrim = 25
import math
x1 = -b + math.sqrt(descrim) / 2*a
x2 = -b - math.sqrt(descrim) / 2*a
print(f"The first root of the quadratic equation is: {x1}.")
print(f"The second root of the quadratic equation is: {x2}.")