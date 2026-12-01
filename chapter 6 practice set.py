#write a program to find the greatest of four number entered by the user .
#a1 = int(input("Enter number 1:"))
#a2 = int(input("Enter number 2:"))
#a3 = int(input("Enter number 3:"))
#a4 = int(input("Enter number 4:"))

#if(a1>a2 and a1>a3 and a1>a4):
   # print("greatest number is a1:",a1)

#elif(a2>a1 and a2>a3 and a2>a4):
#    print("greatest number is a2:,a2")
#elif(a3>a1 and a3>a2 and a3>a4):
   # print("greatest number is a3:,a3")
#elif(a4>a1 and a4>a2 and a4>a3):
 #   print("greatest number is a4:,a4")


 #write a program to find out whether a student has passed or failed if it requires total 40% and atleast 33% in each subject to pass . assume three subject and take marks as an input from the user .
#marks = int(input("Enter marks 1:"))
#marks = int(input("Enter marks 2:"))
#marks = int(input("Enter marks 3:"))

# check for total percentage
#total_percentage = (10*(marks1 + marks2 + marks3))/300

#if (total_percentage>=40 and marks1>33 and marks2>33 and marks3>33):
#    print("you are passed")
#else:
#    print("you failled,try again ")


 #   A spam comment is defined as a text containing following keywords :
#"Make a lote money" , "buy now" ,"subscribe this", "click this" , write a program to detect these spams .
#p1 = "make a lote of money"
#p2 = "buy now"
#p3 = "subscribe this"
#p4 = "click this"

#message = input("enter your comment :")

#if(p1 in message) or ( p2 in message) or ( p3 in message) or( p4 in message):
 #   print("this comment is a spam")
#else:
#    print("this comment is not a spam")



    # write a program to find whether a given user name contains less than 10 charactor or not .


#username = input("Enter username")

#if(len(username)<10):
 #   print("your user name contains less than 10 characters")
#else:
 #   print(all is well)




      # write a program which finds out whether a given name is present in a list or not .
#l =  ["chandan","kundan","rahhul","shubham","mithelesh"]

#name = input("Enter your name :")
#if(name in l):
 #   print("yopur name is in the list")
#else:
 #   print("your name is not in the list")



# write a program to calculate the grade of of a student from his marks from the following scheme :
#90-100=>Ex
#80-90=>A
#70-80=>B
#60-70=>c
#50-60=>D
#<50  =>F

#marks = int(input("Enter your marks:"))
#if(marks<=100 and marks>=90):
 #   grade = "Ex"
#elif(marks<=90 and marks>=80):
#    grade = "A"
#elif(marks<=80 and marks>=70):
##    grade = "B"
##   grade = "C"
#elif(marks<=60 and marks>=50):
#    grade = "D"
#elif(marks<=50):
 #   grade = "F"
#print("your grsdde is :",grade)



#write a program to find out whether a given post is talking about "harry or not .
post = input("Enter the post")
if("harry" .lower() in post.lower() ):   # due to the .lower(case) this program print this post is talking about harry when we use all capital letter in harry also . if we dont use .lower the answer will be opposite this .
    print("this post is talking about harry")
else:
    print("this post is not talking about harry")

