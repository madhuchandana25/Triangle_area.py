# Triangle_area.py
print("25331A05P0 | Triangle areas")
import math
a = float(input("Enter first side: "))
b = float(input("Enter second side: "))
c = float(input("Enter third side: "))
if a + b > c and a + c > b and b + c > a:
   s = (a + b + c) / 2
    area = math.sqrt(s * (s-a) * (s-b) * (s-c))
    print("\nArea:", round(area, 2))
    if a == b == c:
        print("Type: Equilateral Triangle")
    elif a == b or b == c or a == c:
        print("Type: Isosceles Triangle")
    else:
        print("Type: Scalene Triangle")
else:
    print("Invalid triangle!")
