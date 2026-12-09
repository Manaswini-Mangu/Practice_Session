"""
print("---------------------------------------------------------")
print("shopping bill")
total = 0
names = input(" enter product_names:")
quantities = int(input(" enter product_quantities:"))
prices = int(input("enter product_prices:"))
cost = quantities * prices
total = total + cost
print(" product cost:", cost)
print(" total amount:", total)
"""


"""
print("---------------------------------------------------")
id = 40
name = "anitha"
dept = "IT"
basic_salary = 45000
HRA = basic_salary * 20/100
print("HRA:", HRA)
DA = basic_salary * 10/100
print("DA:", DA)
gross_salary = HRA + DA +basic_salary
print("gross_salary:", gross_salary)
"""


"""
a = int(input("enter a num1"))
b = int(input("enter a num2"))
print("Addition:", a + b)
print("subtraction:", a - b)
print("multiplication:", a * b)
print("division:", a / b)
print("floor division:", a // b)
print("modulus:", a % b)
print("exponentiation:", a ** b)
"""

"""
a = int(input("enter a num1"))
b = int(input("enter a num2"))
print("greater no:", a > b)
print("less no:", a < b)
print("equal to:", a == b)
"""


"""
a = int(input("enter a number:"))
b = 50
a += b
print("addition assignment:", a)
a -= b
print("subtraction assignment:", a)
a *= b
print("multiplication assignment:", a)
a /= b
print("division assignment:", a)
a //= b
print("floor division assignment:", a)
a %= b
print("modulus assignment:", a)
a **= b
print("exponentiation assignment:", a)
"""


"""
age = int(input("enter age:"))
percentage = int(input("enter percentage:"))
income = int(input("enter income:"))
if ((age > 18) and (age <= 25) or (percentage >= 85) and (income < 300000)):
    print("eligible for a schlorship")
else:
    print("not eligible for a schlorship")
"""



"""
S = input("enter any programming languages:")
list = ["Python", "Mysql", "FastAPI", "genAI", "HTML"]
if S in list:  
    print("Language available:", S)
elif S not in list:
    print("Language not available:", S)
else:
    print("empty")
""""
