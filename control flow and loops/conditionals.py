age =int(input("Enter Your Age:"))

if(age>18):
    print("You Can Drive")
elif(age==18):
    print("You May Eligible to Drive")
elif(age==0):
    print("You Are Children")
elif(age<0):
    print("This Age Never Exists ")
else:
    print("You Cannot Drive")
    
