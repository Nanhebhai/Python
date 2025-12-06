# numbers = [1, 2, 3, 4, 5]
# mixed = [10, "hello", 3.14]

# my_list = [1, 2, 3]

# my_list.append(4)   # [1, 2, 3, 4]
# print(my_list)
# my_list.insert(1, 99)  # [1, 99, 2, 3, 4]
# print(my_list)
# my_list.remove(2)   # [1, 99, 3, 4]
# print(my_list)
# my_list.pop()       # Removes last element -> [1, 99, 3]
# print(my_list)
# my_list.reverse()   # [3, 99, 1]
# print(my_list)
# my_list.sort()      # [1, 3, 99]
# print(my_list)


# squared = [x**2 for x in range(5)]
# print(squared)  # Output: [0, 1, 4, 9, 16]

# table =[]

# for i in range(1,11):
#     table.append(5*i)
    
# print(table)

table = [5*i for i in range(1,11)]
print(table)