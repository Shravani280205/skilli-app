def quick_sort(arr):

    if len(arr) <= 1:
        return arr

    pivot = arr[0]

    left = []
    right = []

    for i in arr[1:]:

        if i <= pivot:
            left.append(i)

        else:
            right.append(i)

    return quick_sort(left) + [pivot] + quick_sort(right)


# Accept array elements from user

arr = list(map(int, input("Enter array elements: ").split()))

print("Original Array:", arr)

result = quick_sort(arr)

print("Sorted Array:", result)
