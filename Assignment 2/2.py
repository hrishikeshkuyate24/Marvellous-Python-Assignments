a = 10
b = 10

print(id(a))     #140729614116248
print(id(b))     #140729614116248

# memory address for both a and b variable same as same data (data type int) value stored inside it

a = [10]
b = [10]

print(id(a))      #2743822824640
print(id(b))      #2743822709248

#Memory address for a and b variable is different as data value same but it is array (list) data type