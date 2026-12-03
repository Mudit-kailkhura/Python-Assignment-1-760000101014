# Q10. Write a program to swap two variables without using a temporary variable.
a = 5
b = 10
print("Before swap: a =", a, "b =", b)
a = a + b
b = a - b
a = a - b
print("After swap: a =", a, "b =", b)
