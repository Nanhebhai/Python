# Question 1
name = "Nannehelal Gurjar"
print(name[0])
print(name[-1])
print(len(name))

# Question 2
a = "Hello"
b= "World"
print(a+" "+ b)

# Question 3
text = "Python Programming"
print(text[0:6])
print(text[-6:])
print(text[::2])#skip 2 character

# Question 4
text = "Python Programming"
print(text[::-1])

# Question 5
text = "Python Programming"
print(text.strip())
print(text.title())
print(text.count("o"))

# Question 6
name = "john"
age = 24
print(f"My name is {name} and I am {age} years old.")

# Question 7
name = "john"
age = 24
print("My name is {} and I am {} years old.".format(name,age))

# Question 8
sentence = "Coding in Python is fun"
new = sentence.replace("fun","awesome")
print(sentence)
print(new)

# Question 9
sentence = "Coding in Python is fun"

new = sentence.index("Python")
print(new)

# Question 10
sentence = "Coding in Python is fun"

new = sentence.upper()
print (new)

# Question 11
sentence = "Coding in Python is fun"
sum =0
vowels = ['a','e','i','o','u']
for char in sentence.lower():
    if(char in vowels):
        sum+=1
        
print(f"there are {sum} vowels in this sentence")

# Question 12
str1 = "madam"
if(str1==str1[::-1]):
    print("the string is palindrome:")
else:
    print("string is not palindrome")