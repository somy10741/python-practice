# Function definition
# def calc_sum(a,b): #parameters
#     return a + b

# sum = calc_sum(2,3) #function call, arguments
# print(sum)

# # average of 3 numbers
# def avg(a,b,c):
#     z = a+b+c
#     z= z/3
#     return z

# avg_sum = avg(3,2,5)
# print(int(avg_sum))

# Write a function to print the length of a list
# def print_Len(val):
#     print(len(val))
#     return len(val)

# list = [3,4,"somesh",9]
# print_Len(list)

# Write a function to print the elements of a list in a single line
# def print_List(val):
#     for item in val:
#         print(item,end=" ")

# list = [3,4,"somesh",9]
# print_List(list)

# # WAF to find the factorial of n (n is the parameter)
# def factorial(a):
#     z= 1
#     for val in range(1,a+1):
#        z = val * a
#     return z

# fact =  factorial(4)
# print(fact)

# Write a function to convert usd to inr
# def cnvt_usd_to_inr(a):
#     print(a, "USD =",90*a,"INR")

# cnvt_usd_to_inr(3)

# # Write a function to print the odd or even
# def check_even_or_odd(a):
#     if(a%2 == 0):
#         print("It is even")
#     else:
#         print("It is odd")

# check_even_or_odd(9)

#<-------------------Recursion--------------------->
# Write a function to 5,4,3,2,1 with the help of recurion

def show(a):
    if(a==0):
        return
    print(a,end=" ")
    show(a-1)
    print(a,end=" ")
    show(a-1)
show(2)


