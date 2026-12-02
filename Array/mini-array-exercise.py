# Array exercise 

numbers = [ 5,10,15,20]
target = 20
seen = {}
for index, value in enumerate(numbers):
    print(index, value)
for i in numbers:
    if 10 in numbers:
        print("found")

# Calculating complement 
for index, value in enumerate(numbers):
    complement = target - value
    print(value, complement)
seen = {}
seen[5] = 0
seen[10] = 1
seen[15] = 2
print(seen)
for i in seen:
    if 10 in seen:
        print("found")
print(seen[10])
# Building a dictionary from a list
for index, value in enumerate(numbers):
    seen[value] = index
    complement = target - value
    if complement  in seen:
        print("found")
print(seen)

