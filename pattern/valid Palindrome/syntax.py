// Valid palindrome
# What kind of syntax I need to know inorder to solve valid palindrome problems
# Variables and data types

s = "Hello"        # str (string)
n = 5              # int
flag = True        # bool (capital T / F)
flag2 = False

print(s)
print(len(s))

# Comparision operator 

# the out put of comparision operator is always boolean
print(5 == 5)      # True
# =  assign operator 
# == comparing operator 

# Logical operators 

True and False
True or False
not True

# conditionals 

x = 10 
if x > 5:
    print("x is bigger than 5")
else:
    print("x is smaller than 5")

# Functions
def add (a,b):
    return a + b
print(add(5,10))

# Part two 

# Strings

# Strings are immutable we can't change the value of a string.
s = "Girl"
# s[0] = "B" this gives us an error 
print(s)

# Indexing 

# Each character have got a position starting at 0.
# Racecar R = 0 and -7

# Slicing 
# s["start": "stop": "step"]
l = "abcdef"
print(l[1:4])
# the final element is execluded in the output
print(l[:2])
print(l[:])
print(l[::-1])     #this is used to reverse a string 
print(l[::-2]) # this is used to reverse a string and skip every second character.

# Concatenation and repetition of strings
q = "ab" + "cd"
print(q)
r = "ab" * 3
print(r)
# Membership 
print("a" in "cat")

# Comparing strings
print("cat" == "cat")
print("cat" == "CAT")

# String methods I need to know

d = "Hello everyone"
print(d.lower())
print(d.upper())
print(d.isalnum())
print(d.isalpha())
print(d.isdigit())

# Loops 
for ch in "abc":
    print(ch)

# for loop with range
for i in range(5):
    print(i)

for i in range(len(s)):
    print(i, s[i])
# while loop 

i = 4 
while i < 0:
    print(i)
    i+=1
# List comprehension 

