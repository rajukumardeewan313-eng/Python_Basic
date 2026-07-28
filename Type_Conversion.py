# Type conversion means change a data type  value form one to the other
# Implicit conversion
a = 10 # Int 
b = 3.14 # Float
print( a + b ) # python automatically converts to the float
# Explicit conversion
x = "5" # Str
y = int(x) # int
print(y+10) # manually converts from str->int
print(type(y))
# str->int
a = int("4")
print(a)
print(type(a))
# float -> str
z = int(3.14)
print(z)
print(type(z))
# int -> float
h = float(4)
print(h)
print(type(h))
