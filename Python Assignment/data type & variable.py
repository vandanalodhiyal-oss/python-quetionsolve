# =============================================
#      Data Type and Variable---1 Assinment
# =============================================

# Q-1-- Give a command that displays your introduction in 3 lines.

print("Good Evening, My Name is Vandana.")
print("I am from Nainital , Uttarakhand")
print("I have Completed my B.sc in ZBC from Kumaun University Haldwani Nainital")


print()
# Q-2-- create a variable, store an integer value in it, and print the value.

number = 2121 
age = 22
print ("Number-" ,number)
print ("Age-" ,age)


print()
# Q-3-- create variables , print details, and update company.

# Print name, age, and company.
name = "Vandana Lodhiyal"
age = 22
company = "Microsoft"
print("Name-" ,name)
print("Age-" ,age)
print("Company-" ,company)

# Display the message "After 5 years".
print("After 5 Years")

# Update the company variable and print the new company.
company = "Google"
print("Company-" ,company)


print()
# Q-4-- A variable and store the value of pi in it. Display the value and check the type of it.

pi_value = 3.1415926
print(pi_value , type(pi_value))


print()
# Q-5-- swap the value of a and b using a third variable.

a=2
b=3

x=a   # third variable------a ki old value 2 save

a=b   # b ki old value 3 , a main dali
b=x   # old a ki value 2 , b main dali

print(a,b) 


print()
# Q-6-- swap value without using a third variable 

a=5
b=10

a=a+b    # (5+10)    a=15
b=a-b    # (15-10)   b=5
a=a-b    # (15-10)   a=10

print(a,b)


print()
# Q-7-- Data type check

a = 345      #int
b = 70.8     #float
c = "22345"  #str

print(type(a), type(b), type(c))


print()
# Q-8--  Check the data type of the following

# a 20+20                       (int)
# b '45+73'                     (str)
# c 'True + False * 0'          (str)
# d 32+8.0                      (float)
# e 7834+57.9993                (float)

print(type(20+20))                              
print(type('45+73'))                             
print(type( 'True + False * 0'))
print(type(32+8.0))
print(type(7834+57.9993))
print()




# =============================================
#      Data Type and Variable---2 Assinment
# =============================================

# Q--1 Create variable to store student information and display their value.

student_name = "Vandana"
student_age = 22
city = "Haldwani"
stream = "Science"

print("Student Name -" ,student_name)
print("Student Age-" ,student_age)
print("City-" ,city)
print("Stream-" ,stream)
print()


# Q--2 Create variable with diffrent data types and check their type.

total_marks = 430                                                            #int
student_grade = "A"                                                          #str
percentage = 85.5                                                            #float
result_clear = True                                                          #bool

print("Total Marks-" ,total_marks)
print("Grade-" , student_grade)
print("Percentage-" , percentage)
print("Reault Clear-" , result_clear)
print()


# Q--3 Update a student total marks.

total_marks = 430
print("Original Total Marks-" ,total_marks)

total_marks = total_marks + 20
print("Updated Total Marks-" , total_marks)
print()


# Q--4 Store and display a student result status.

result = True
print("Result-" ,result  , type(result))
print()


# Q--5 Store and Display a student subject name.

subject = ("Hindi" , "English" , "Physics" , "Chemistry" , "Biology")
print("Subject-" ,subject , type(subject))
print()


# Q--6 Store and Display a student scholarship status.

scholarship_status = True
print("Scholarship-" , scholarship_status , type(scholarship_status))















