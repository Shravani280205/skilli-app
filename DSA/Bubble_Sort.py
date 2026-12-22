# Bubble Sort Function

def Bubble_Sort(arr):

    n = len(arr)

    for i in range(n):

        for j in range(0, n-i-1):

            if arr[j] > arr[j+1]:

                arr[j], arr[j+1] = arr[j+1], arr[j]

    return arr


# Binary Search Function

def Binary_Search(arr, key):

    low = 0
    high = len(arr) - 1

    while low <= high:

        mid = (low + high) // 2

        if arr[mid] == key:

            return mid

        elif arr[mid] < key:

            low = mid + 1

        else:

            high = mid - 1

    return -1


# Main Program

arr = list(map(int, input("Enter array elements: ").split()))

print("Original Array:", arr)

# Sorting

Bubble_Sort(arr)

print("Sorted Array:", arr)

# Searching

key = int(input("Enter element to search: "))

result = Binary_Search(arr, key)

if result != -1:

    print("Element found at index:", result)

else:

    print("Element not found")
