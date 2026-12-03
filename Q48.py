# Q48. Write a program to demonstrate the use of print() with multiple variables and formatted output.
name = "Mudit"
age = 20
marks = 85.5
print("Name:", name, "Age:", age, "Marks:", marks)
print(name, age, marks, sep=" | ")
print("Hello", end=" ")
print("World")
print(f"Name: {name}, Age: {age}, Marks: {marks:.2f}")
print("Name: {}, Age: {}, Marks: {:.1f}".format(name, age, marks))
print("Name: %s, Age: %d, Marks: %.2f" % (name, age, marks))
