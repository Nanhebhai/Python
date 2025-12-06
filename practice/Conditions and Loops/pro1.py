# Question 1
a = int(input("Enter any Number: "))
if(a>0):
    print("Positive Number")
elif(a<0):
    print("Negative Number")
else:
    print("Zero")

# Question 2
age=int(input("Enter your age: "))
if(age>18):
    print("You are eligible to vote")
elif(age==18):
    print("Ask to the Election Commision")
else:
    print("You are not eligible to vote")

# Question 3
a=int(input("Enter any Number:"))
if(a%2==0):
    print("Even Number")
else:
    print("Odd Number")

# Question 4
a=int(input("enter any number out of 1 to 7:"))
match a:
    case 1:
        print("Monday")
    case 2:
        print("Tuesday")
    case 3:
        print("Wednesday")
    case 4:
        print("Thursday")
    case 5:
        print("Friday")
    case 6:
        print("Saturday")
    case 7:
        print("Sunday")

# Question 5
a=int(input("Enter number 1:"))
b=int(input("Enter number 2:"))
z=input("Enter operator(+,-,*,/):")
match z:
    case "+":
        print("Addition is:",a+b)
    case "-":
        print("Subtraction is:",a-b)
    case "*":
        print("Multiplication is:",a*b)
    case "/":
        print("Division is:",a/b)
    case _:
        print("Invalid operator")

# Question 6
for i in range(1,11):
    print(i)

# Question 7
a =int (input("Enter any Number: "))
for i in range(1,11):
    print(a*i)

# Question 8
sum=0
for i in range(1,101):
    sum=sum+i
print("Sum is:",sum)

# Question 9
for i in range(1,6):
    for j in range(1,i+1):
        print("*",end=" ")
    print()

# Question 10
a=0
while(a<11):
    print(a)
    a=a+1

# Question 11
password = "Naman@123"
entered_pass = input("Enter Password: ")
while(entered_pass!=password):
    entered_pass=input("Wrong password! Try Again and Enter Password: ")
print("Success! you are logged in")

# Question 12
num = 45222
print(int(str(num)[::-1]))

# Question 13
for i in range(1,11):
    if(i==7):
        break
    print(i)

# Question 14
for i in range(1,11):
    if(i==5):
             continue
    print(i)

