import datetime
from utils import add, subtract

print("My name is Jubayer Al Mahmud")
print("Today's date is:", datetime.date.today())

a,b = map(int, input("Enter two numbers: ").split())
print("The sum of the two numbers is:", add(a, b))
print("The difference of the two numbers is:", subtract(a, b))