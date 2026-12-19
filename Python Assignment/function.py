# Create a function to greet the user

def greet_user(name):
    print(f"Hello {name}, welcome to the program!")

user_name=input("Enter your name:")
greet_user(user_name)
print()

# Create a funcation to display user details

def cendidate_information(name, age, city, company, Profile):
    print(f"Hello , I am {name}. I am {age} years old and I live in {city}. I work at {company} and my profile is {Profile}.")

name = input("Enter your name:")
age = input("Enter your age:")
city = input("Enter your city:")
company = input("Enter your company:")
Profile = input("Enter your profile:")

cendidate_information(name, age, city, company, Profile)
print()

# Create a function to calculate and return the area of a rectangle

def rectangle_area(leanth , breadth):
    area = leanth * breadth
    return area

leanth = float(input("Enter leanth:"))
breadth = float(input("Enter breadth"))

result=rectangle_area(leanth,breadth)
print(f"Area of rectangle is:{result}")
print()

# Create a funciton to calculate BMI and Display its categogy

def calculate_bmi(weight, height):
    bmi = weight / (height ** 2) * 10000  # Convert height from cm to meters
    return bmi

weight = float(input("Enter your weight in kg:"))
height = float(input("Enter your height in cm:"))

bmi = calculate_bmi(weight, height)

print(f"Your BMI is: {bmi:.2f}")
print("BMI Categories:")

print(f"Underweight: {bmi < 18.5}")
print(f"Normal weight: {bmi>=18.5 and bmi<=24.9}")
print(f"Overweight: {bmi>=25 and bmi<=29.9}")
print(f"Obesity: {bmi >= 30}")
print()

# Create a funcation to calculate simple interest and repayment amount

def calculate_simple_interest(principal, rate, time): 
    simple_interest = (principal * rate * time) / 100
    return simple_interest

principal = float(input("Enter the principal amount:"))
rate = float(input("Enter the rate of interest:"))
time = float(input("Enter the time period:"))

simple_interest = calculate_simple_interest(principal, rate, time)
print(f"Simple Interest is: {simple_interest}")

repayment_amount = principal + simple_interest
print(f"Total Repayment Amount is: {repayment_amount}")
print()

# Create a funcation to calulate the total surface area of a cylinder

def calculate_cylinder_surface_area(radius, height):
    surface_area = 2 * 3.14* radius * (radius + height)
    return surface_area

radius = int(input("Enter the radius of the cylinder:"))
height = int(input("Enter the height of the cylinder:"))

result = calculate_cylinder_surface_area(radius, height)

print(f"Total Surface Area of the Cylinder is: {result}")
print()

# Create a funcation to calculate the valum of a cone

def calculate_cone_volume(radius,height):
    volume = (1/3) * 3.14 * (radius ** 2) * height
    return volume

radius = int(input("Enter the radius of the cone:"))
height = int(input("Enter the height of the cone:"))

result = calculate_cone_volume(radius, height)

print(f"Volume of the Cone is: {result}")
print()

# Create a funcation to return quotient and remainder
def calculate_quotient_and_remainder(dividend, divisor):
    quotient = dividend // divisor
    remainder = dividend % divisor
    return quotient, remainder

first_number = int(input("Enter the first number:"))
second_number = int(input("Enter the second number:"))

q , r = calculate_quotient_and_remainder(first_number, second_number)
print(f"Quotient: {q}")
print(f"Remainder: {r}")