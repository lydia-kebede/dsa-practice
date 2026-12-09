print("Hello from two.py")

numbers = [1, 2, 3, 4, 6, 7, 8, 9, 10]
target = 10

left = 0
right = len(numbers) - 1

while left < right:
    total = numbers[left] + numbers[right]

    if total == target:
        print(numbers[left], numbers[right])
        left += 1
        right -= 1

    elif total < target:
        left += 1

    else:
        right -= 1

# Exercise two 
num = [1, 2, 4, 6, 8, 9, 11]
target = 13
left = 0
right = len(num) - 1

while left < right:
    total_num = num[left] + num[right]
    if total_num == target:
        print(num[left], num[right])
        left += 1
        right -= 1
    elif total_num < target:
        left += 1
    else:
        right-= 1

# Exercise three

n = [10, 20, 30, 40, 50, 60]
print(n[::-1])

# Exercise four 
word = "racecar"
left = 0
right = len(word) -1 
is_palindrome = True
