#tuple_1
my_tuple = ("a", "b", "c", "d")
new_tuple = []

for i in my_tuple:
    new_tuple.append((my_tuple.index(i), i))

new_tuple = tuple(new_tuple)
print(new_tuple)

#tuple_2
my_tuplee = ("apple", "banana", "ok")
new_tuplee = []

for i in my_tuplee:
    new_tuplee.append(i[::-1])

new_tuplee = tuple(new_tuplee)
print(new_tuplee)
