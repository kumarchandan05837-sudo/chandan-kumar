#a = 12
#b = 67
#c = 78
#average = (a + b + c)/3
#print(average)
#
#
#a =56
#b = 78
#h = 89
#average = (a + b +h)/3
#print(average)
#
#
#a = int(input("enter your number"))
#b = int(input("enter your number"))
#c = int(input("enter your number"))
#average = (a+b+c)/3
#print(average)

# function defenation
#def avg():
#    a = int(input("enter your number"))
#    b = int(input("enter your number"))
#    c = int(input("enter your number"))
#    average = (a+b+c)/3
#    print(average)
# function call
#avg()
#print("thank u")
#avg()
#avg()


#def goodday():
#    print("goodday")
#goodday()
#
#
##function with argument:-
#def goodday(name , ending):
#    print("goodday," + name)
#    print(ending)
#
#goodday("harry" ," thank you")
## return value
#
#def goodday(name , ending):
#    print("goodday," + name)
#    print(ending)
#    return"done"
#
#a = goodday("harry" ," thank you")
#print(a)
#
#
# default parameter:-




def goodday(name,ending = "thank you"):
    print(f"goodday,{name}")
    print(ending)
goodday("harry")
goodday("harry", "thanks")



#recursion :-
'''
factorial(0) = 1
factorial(1) = 1
factorial(2) = 2*1
factorial(3) = 3*2*1
factorial(4) = 4*3*2*1
factorial(5) = 5*4*3*2*1

factorial(n) = n*n-1*n-2*n-3*........3*2*1

factorial(n) b= n*factorial(n-1)

'''
def factorial(n):
    if(n==1 or n==0):
        return 1
    return n*factorial(n-1)

n = int(input("enter a number"))
print(f"the factorial of this number is:{factorial(n)}")
    
