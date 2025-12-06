my_tuple = (10, 20, 30,16)
single_element = (5,)  # Tuple with one element (comma required)

print(my_tuple)
b = (3,)
print(single_element)
a,b,c,d=my_tuple
print(a,b,c,d)

print(my_tuple[1])  # Output: 20

my_tuple = (1, 2, 2, 3, 4)
print(my_tuple.count(2))  # Output: 2

print(my_tuple.index(3))   # Output: 3