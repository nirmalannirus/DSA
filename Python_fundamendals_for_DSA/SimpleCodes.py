#1
numbers = [3,7,3,5,1]
max_value = numbers[0]

for num in numbers:
    if num > max_value:
        max_value = num

print(max_value)

#2
text = "hello"
target = 'l'
count = 0

for char in text:
    if char == target:
        count += 1  

print(count)


#3 Find Index of First Negative Number
numbers = [1, 2, -3, 4]

for i in range(len(numbers)):
    if numbers[i] < 0:
        print(i) 
        break
else:
    print(-1) 


#4 Check if List Contains Duplicates
numbers = [1, 2, 3, 4, 2]
new_list = []

for num in numbers:
    if num in new_list:
        print(True)
        break
    else:
        new_list.append(num)
else:
    print(False)


#5 Find All Pairs That Sum to Target
numbers = [1, 2, 3, 4, 5, 6]
target = 7
pair_list = []

for i in range(len(numbers)):
    for j in range(i + 1, len(numbers)):
        if numbers[i] + numbers[j] == target:
            pair_list.append((numbers[i], numbers[j]))

print(pair_list)

#6 Sum of Absolute Differences
numbers = [1, 3, 2, 5]
total = 0
for i in range(len(numbers)-1):
    total += abs(numbers[i] - numbers[i+1])
print(total)
