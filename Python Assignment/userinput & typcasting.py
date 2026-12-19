# User Input & Typecasting---------------

# Take the user name and display a greeting
user_name = input("Enter your name")
print(user_name)


# Calculate the Area of a Rectangle------
# Take the room dimensions and calculate its area.

length = float(input("Enter the leagth of the room:"))
width = float(input("Enter the width of the room:"))

area = length*width
print("Area of the room:" , area)


# Calculate BMI--------
# Take weight and hisgt as input and calculate BMI.

weight = float(input("Enter weight in kg:"))
height = float(input("Enter height in cm:"))

bmi = (weight / (height ** 2)) * 10000
print("BMI:" , bmi)

# Calculate Simple Intrest----
# Take financial detail and calculate simple interest.

principal_amount = float(input("Enter principle amount:"))
interest_rate = float(input("Enter interest rate:"))
time_year = float(input("Enter time in years:"))

simple_intrest = (principal_amount*interest_rate*time_year) /100
print("Simple interest:" , simple_intrest)

# Introduction-----
# Take Intro and display them in a sentence.

name = input("Enter your name:")
age = int(input("Enter your age:"))
city = input("Enter your city:")

print("Hello Everyone, I am " , name,"Iam",age,"year old and I live in",city)

# Shopping Bill Calculator-------
# Take the item price and quantity to calculate the total bill.

item_price = float(input("Enter item price:"))
quantity = int(input("Enter quantity:"))

total_bill = item_price*quantity
print(total_bill)

# Temperature conversion----
# Take temperature in fahrenheit and convert it into celsius.

fahrenheit = float(input("Enter temperature in fahrenheit:"))

celsius =  (fahrenheit-32) * (5/9) 
print("Temperature in Celsius:" , celsius)


# Account Balance-----------
# Take the initial balance and withdrawal amount and calculate the remaining balance.
initial_balance = float(input("Enter initial balance: "))
withdrawal_amount = float(input("Enter withdrawal amount: "))

remaining_balance = initial_balance - withdrawal_amount
print("Remaining balance:", remaining_balance)


# Area of Triangle---------
# Take the base and height of a triangle and calculate its area.

base = float(input("Enter the base of the triangle: "))
height = float(input("Enter the height of the triangle: "))

area = (base * height) / 2
print("Area of the triangle:", area)


# Average of 5 Number------
# Take 5 numbers from the user and calculate their average.

num1 = float(input("Enter first number: "))
num2 = float(input("Enter second number: "))
num3 = float(input("Enter third number: "))
num4 = float(input("Enter fourth number: "))
num5 = float(input("Enter fifth number: "))

total = num1 + num2 + num3 + num4 + num5
average = total / 5
print("Average:", average)


# Perimeter of a rectangle----
# Take the length and breadth and calculate the perimeter of a rectangle.

length = int(input("Enter length: "))
breadth = int(input("Enter breadth: "))

perimeter = 2 * (length + breadth)
print("Perimeter of rectangle:", perimeter)


# check the output of and operator.
A = 80
B = 50

print(A and B)              # A is non zero , so and returns B = 50


# check the output of or opratore.

print(55 or 60)          # or return the  truthy value 55