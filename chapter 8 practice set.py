# write a program using functions to find greatest of three numbers .
#a = 1
#b = 2                                    # dot
#c = 3
#
#def greatest(a,b,c):
#    if(a>b and a>c):
#        return a
#    elif(b>a ,b>c):
#        return b
#    elif(c>a and c>b):
#        return c
#        
#        
#        
#a = 1
#b = 2
#c = 3
#print(greatest(a,b,c))



#write a python program using function to convert celsius to fahrenheit .
#def f_to_c(f):
#    return 5*(f-32)/9
#
#f = int(input("enter temperrature in F"))
#print(f_to_c(f))


# how to you prevent a python print() function to print a new line at the end .
print("a")
print("b")
print("c",end = "")             # end = "" meanig of this, is prevent new line .
print("d", end = "")



#write a recursive function to calculate the sum of first n natural numbers.
#'''
#sum(1) = 1
#sum(2) = 1+2
#sum(3) = 1+2+3
#sum(4) = 1+2+3+4
#sum(5) = 1+2+3+4+5
#
#sum(n) = 1+2+3+4+5+.....n -1+n
#sum(n) = sum(n-1)+n
#
#'''
#def sum(n):
#    if(n==1):
#        return 1
#    return sum(n-1) + n
#print(sum(5))






#write a python function to print first n lines of the following pattern :
#...
#..      for n=3 
#.



#def pattern(n):
#    if(n==0):
#        return
#    print("*"*n)
#    pattern(n-1)
#
#pattern(3)


#write a   python function which converts inches to cms.
#def inch_to_cms(inch):#
#    return inch *2.54
#
#n = int(input("enter value in inches: "))
#
#print(f"the corresponding value in cms is {inch_to_cms(n)}")
#
#
#write a python function to remove a given word from a list and strip it at the same time .


#def rem(l,word):
#    for item in l:
#        l.remove(word)
#        return l                              #dot
#
#l = ["happy" ,"rohan","raju","anu"]
#print(rem(l,"anu"))



#"write a python function to print multiplication table of a given number ."
def multiply(n):
    for i in range(1,11):
        print(f"{n}*{i} = {n*i}")

multiply(5)