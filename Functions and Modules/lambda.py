square = lambda x: x * x
sum = lambda x,y:x+y
print(square(4))  # Output: 16
print(sum(4,6)) 

numbers = [1, 2, 3, 4]
squared = list(map(lambda x: x**2,numbers))
print(squared)  # Output: [1, 4, 9, 16]

