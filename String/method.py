name = "naman"

# name[0]= "R" This will raise an error because strings are immutable in Python

a=len(name)
print(a)

text = "hello world"
print(text.upper()) 
print(text.lower()) 
print(text.title()) 
print(text.capitalize()) 

text = "  hello world  "
print(text.strip())
print(text.lstrip())
print(text.rstrip()) 

text = "Python is fun"
print(text.find("is"))   # Output: 7
print(text.replace("fun", "awesome"))  # Output: "Python is awesome"

text = "apple,banana,orange"
fruits = text.split(",")
print(fruits)  # Output: ['apple', 'banana', 'orange']

new_text = " - ".join(fruits)
print(new_text)  # Output: "apple - banana - orange"

text = "Python123"
print(text.isalpha())  # Output: False
print(text.isdigit())  # Output: False
print(text.isalnum())  # Output: True
print(text.isspace())  # Output: False

print(ord('A'))  # Output: 65
print(chr(65))   # Output: 'A'