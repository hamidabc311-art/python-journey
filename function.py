"""print("============================================================")
print("what is function in python")
# function is reusable block of code which is used to perform a specific task
def cal_multi (a,b):
    multi=a*b
    print(multi)
    return multi
cal_multi(3,5)

# so in the above exampel
# def is a keyword which is used to define the function
# cal_multi is the name of the function
# a and b are the parameters of the function
#parameters are the values which we pass to the function
#return is a keyword which is used to return the value from the function


print("============================================================")

# we also write the function like this
def cal_multi(a, b):
    return a * b

result = cal_multi(3, 5) #15
print(result)

print("============================================================")

# we can also write the function like this
def print_hellow():
    print("Hello, World!")
    # so when we call this function it will print "Hello, World!"
print_hellow() # its output will be "Hello, World!"

print("============================================================")

# task take the avrage of 3 numbers using function
 
def calc_avrage (a,b,c):
    sum= a+b+c
    avrage= sum/3
    print(avrage)
    return avrage
calc_avrage (23,45,67)

print("==============================================================")

print("type of funciton")
# there are two types of function in python

print(" built define function" )
# built-in functions are the functions which are already defined in python 
# print(), len(), type(), etc.
#they are already defined in python and we can use them directly without defining them

print("user define function")
# user define function are those fuction which we make by self in python
def cal_add(a,b=3):
    sum=(a+b)
    print(sum)
    return sum
cal_add(6)
# it answer will be 9
# this function we make by self so this user define function

print("=========================================================================")


# lets practise some question
# Q1: write the program to print the length of list (list as parmeter)

name=["hamid","khan","class","eleven"]
captin=["imran khan","baber","virat kholi"]
def print_len (list):
    print(len(list))
    return list
print_len(name)
print_len(captin)



# Q2: wtp to covert usd to pkr
def converter(usd):
    pkr = usd*277
    print (pkr)
    return pkr
converter(3)
"""

#  Q3: wtf to find the factorial of n (n is the paremter of function)
# def factorail (n):
#     fact=1
#     for i in range(1,n+1):
#         fact=fact*i
#     print(fact)
#     return fact
# factorail(5)

print("=========================================================================")
# what is lambda function in python
# lambda function is a small anonymous function which can take any number of
# arguments but can only have one expression
# x = lambda a, b : (f"the sum of {a} and {b} is {a+b}")
# print(x(5,6))


print("============================================================================")

# what  is recursion in python
# recursion is a process in which a function calls itself
def addition(n):
    if n==1:
        return 1
    else:
        return n + addition(n-1)
print(addition(5)) # its output will be 15