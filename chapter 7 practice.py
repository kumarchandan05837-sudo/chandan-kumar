# write a program to print multiplication table of a given number using for loop .
#n = int(input("enter a number"))
#for i in range(1,11):
#    print(f"{n} *{i} = {n*i}")


    #write a program to greet all the person names stored in a list "l" which starts with s .
    #["harry","sohan","sachin","rahul"]


#i = ["rahul","harry","sohan","sachin"]

#for name in i:
#    if(name.startswith("s")):
#        print(f"hello{name}")


#attempt problem no 1 using while loop:-
#n = int(input("enter a number :"))
#i = 1
#while(i<11):
#    print(f"{n} * {i} = {n * i}")
#    i +=1


# write a program to find whether  a given number is prime or not .
n = int(input("Enter a number : "))
for i in range(2,n):
    if(n%i) == 0:
        print("number is not prime")

else:
    print("number is prime")

# write a program to find the sum of first n natural number using whiile loop .
#n = int(input("enter the number"))
#i= 1
#sum = 0
#while(i<=n):
#    sum +=i
#    i+=1
#
#print(sum)


# write a program to calculte the factorial of a given number using the loop :-

#n = int(input("enter the number :"))
#product = 1
#for i in range(1,n+1):
#    product = product*i
#
#print(f"the factorial of {n}is {product}")


# write a program to print the following star patterns.
#  .
# ...
#.....    for n = 3


#n = int(input("enter the number: "))     # dot not right 
#for i in range(1,n+1):
#    print(""*(n-i),end = "")
#    print("*"* (2*i-1),end = "")
#    print("")



# write a program to print the following pattern .
#...
#. .     for n = 3                    # dot
#...


n = int(input("enter the number:"))
for i in range(1,n+1):
    if(i==1 or i==n):
        print("*"* n,end = "")
    else:
        print("*",end="")
        print(""*(n-2),end = "")
        print("*",end = "")
    print("")