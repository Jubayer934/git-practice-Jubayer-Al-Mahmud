import datetime
from utils import add, subtract, multiply, divide

print("My name is Jubayer Al Mahmud")
print("Today's date is:", datetime.date.today())

a,b = map(int, input("Enter two numbers: ").split())
print("The sum of the two numbers is:", add(a, b))
print("The difference of the two numbers is:", subtract(a, b))
print("The product of the two numbers is:", multiply(a, b))
print("The quotient of the two numbers is:", divide(a, b))  