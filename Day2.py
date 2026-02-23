# complex data type
x=10+20j
print(x.real)
print(x.imag)
print(type(x))

# bytes data type immutable
x=[65,66,67,68,100]
y=bytes(x)
print(y[0])
print(type(y))

# bytearray data type Mutable
x=[65,66,67,68,100]
y=bytearray(x)
print(y[0])

# single object creation, if value will be same it will not create new object
a=10
b=10
print(id(a)) # 140729256289688
print(id(b)) # 140729256289688

# input function derfault string , run time input
name=input("Enter your name:")
print("Welcome ",name)

name=int(input("Enter your age:"))
print("Your age is:",name)