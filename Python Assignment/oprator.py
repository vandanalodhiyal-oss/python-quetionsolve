# =============================================
#      Oprators---Assinment
# =============================================

# Q--1 Calculate the expression using operator precedence.

a=6+7-8/4**5

print(a , "Data Type-",type(a))
print()


# Q--2 Calculate the total shopping bill and final amount after discount.

notebook_price=50*2
pen_price=20*5
school_bag_price=500

total_bill=notebook_price+pen_price+school_bag_price

print("Total Shopping Bill: ", total_bill ,"Data Type-",type(total_bill))

discount=total_bill*10/100
print("Discount: ", discount ,"Data Type-",type(discount))

final_amount=total_bill-discount
print("Final Amount: ", final_amount ,"Data Type-",type(final_amount))
print()


# Q--3 check the data type-----

print(type(4/2))            #float
print(type(4//2))           #int
print()

# Q--4 calculate chocolate distribution among student.

total_chocolates=100
total_students=8

chocolates_per_student=total_chocolates/total_students                # / (Division oprator)
print("Chocolates per student: ", chocolates_per_student ,"Data Type-",type(chocolates_per_student))

whole_chocolates_per_student=total_chocolates//total_students               # // (Floor Division oprator)
print("Whole chocolates per student: ", whole_chocolates_per_student ,"Data Type-",type(whole_chocolates_per_student))

remaining_chocolates=total_chocolates%total_students                # % (Modulus oprator)
print("Remaining chocolates: ", remaining_chocolates ,"Data Type-",type(remaining_chocolates))
print()


# Q--5 check the data type-----

a= 12                    # int
print(type(a))

a='12345'                #str
print(type(a))
print()


# Q--6 check the result------------

result = 2+3/4**1==2.00              # equal nahi hai value
print(result )
print()


# Q--7 check whether employee achieved the sales target.

employee_name="vandana"
monthly_sales=100000
sales_target=80000

print(monthly_sales==sales_target)            
print(monthly_sales>sales_target)
print(monthly_sales<sales_target)
print(monthly_sales>=sales_target)
print(monthly_sales<=sales_target)
print()


# Q--8 Suppose, there are 5 rupees in your pocket.

# I am giving you 17 Rs. How many rupees do you have now?

rupees=5                      # starting balance

rupees+=17                    # add 17 to the existing 5
print( rupees)                #22

#Now I am giving you 39 Rs. How many rupees do you have now?

rupees+=39                    # add 39 to the update 22
print( rupees)

# Now I am taking 23 Rs. back. How many rupees do you have now?

rupees-=23                    #subtract 23 and update
print( rupees)

# Again I am giving you 932 Rs. How many rupees do you have now?

rupees+=932                    # add 932 and update
print( rupees)
print()



# Q--9 calculate the arithmetic expression.

total_calculation= 5+3-2/2                  # (2/2=1.0 , 5+3=8 , 8-1.0=7.0)

print("Total Calculation: ", total_calculation ,"Data Type-",type(total_calculation))
print()


# Q--10  Manage money through diffrent financial transactions.

current_balance=2000

# decide to buy a book for 400 rupees.
current_balance-=400               
print(" after buying book: ", (current_balance))    

# receive 300 rupees from a friend.
current_balance+=300
print(" after receiving money: ",(current_balance))    

# donate 20 percent of the current balance,
charity_donation=current_balance*20/100
current_balance-=charity_donation
print(" after donating 20%: ", (current_balance))

# add 500 rupees in your pocket. 
current_balance+=500
print(" after adding balance: ",(current_balance))

# split the  amount equally between two persons.
split_amount=current_balance/2
print(" After splitting balance: ", (split_amount))
