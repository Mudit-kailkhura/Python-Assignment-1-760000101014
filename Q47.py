# Q47. Write a program to demonstrate the use of list(), tuple() and dict() constructors.
my_list = list("abc")
my_tuple = tuple([1, 2, 3])
my_dict = dict(name="Mudit", age=20)
print("list():", my_list)
print("tuple():", my_tuple)
print("dict():", my_dict)
print("list from tuple:", list((10, 20, 30)))
print("dict from pairs:", dict([("a", 1), ("b", 2)]))
