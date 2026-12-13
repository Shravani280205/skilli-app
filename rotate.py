arr = [1, 2, 3, 4, 5, 6, 7]
r = 3

r = r % len(arr)
tempArr =[]
for i in range(r):
    tempArr.append(arr[i])

for i in range (0, len(arr) - r,1):
    arr[i] = arr[i+r]


j = 0

for i in range(len(arr) - r, len(arr)) :

    arr[i]= tempArr[j]
    j += 1
print(arr)