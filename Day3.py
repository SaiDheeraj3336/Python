#"""
#Literals, Punctuators,Operators,...
#Literals --> These are the constants assigned to a variables
name = "Sylverster"
age = 77
fees = 25000000
validation = True
print(fees)
print(type(fees))
print(type(validation))

#Punctuators --> They help in storing data --> [], (), {}
                # [] --> Lists; () --> Tupple; {} --> Dictionaries and Sets
#Operators --> Used to perform Arithmetic operations over operands
                # + (Addition)
                # - (Subtraction)
                # * (Multiplication)
                # / (Division)
                # % (Modulo for Remainder)
                # ** (Power or exponential)
                # // for absolute value without decimals after division
price = 1250
discount = 0.05
total_bill = price - discount*price
tax = 0.05 * total_bill
final = total_bill + tax
print(total_bill)
print(final)
#"""
#DataTypes --> We have built in datatypes --> Numeric, Boolean, None, Sequences(collections) --> strings, List, Tupples, Dictionaries used for Mapping
#Python by default allows type (Implicit)
# Numeric --> int, float, complex

#int
age = 22
print(age)
print(type(age))

#float --> discount, prices, scintific calculations, etc
discount = 0.05
price = 149.99
temperature = 37.3
print(type(price))


#complex --> real and imaginary values.
# but instead of i, we use j in data values for complex numbers in python
data = 2 + 4j
print(data)
print(type(data))


#Boolean --> Used for Validation
valid = True
print(valid)
print(type(valid))


# Typecasting --> Converting one type to another
#int --> float, complex, boolean
#Every built in datatype is a built-in function..

age = 9
b = float(age)
c = float()
d = complex(b)
print(b)
print(age)
print(type(b))
print(c)
print(d)
e = bool(d)
print(e)

c = float()
print(c)
print(type(c))
d = complex(age)
print(d)
e = bool(age) # bool(anything) = True
# bool(nothing) = False i.e. bool() = False
sai = True
suraj = float(sai)
print(suraj)


#float
score = 9.9 #float --> int
a = int(score)
print(a)
print(type(a))

b = complex(score)
print(b) #float --> complex

c = bool(score)
print(c) #float --> boolean

#boolean
valid = True
print(int(valid)) #boolean --> int
print(float(valid)) #boolean --> float
print(complex(valid)) # boolean --> complex

#complex

value = 42 + 10j
print(int(value.real)) #complex --> int
print(float(value.real))#complex --> float
print(bool(value))#complex --> bool


