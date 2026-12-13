# class Solution:
#     def duplicateZeros(self, arr: list[int]) -> None:

        # def shift(i, arr):
        #     for j in range(len(arr) - 1, i, -1):
        #         arr[j] = arr[j - 1]

        # i = 0

        # while i < len(arr):

        #     if arr[i] == 0:
        #         shift(i, arr)

        #         if i + 1 < len(arr):
        #             arr[i + 1] = 0

        #         i += 2

        #     else:
        #         i += 1
arr = [1,0,2,3,0,4,5,0]
i = 0

# for i in range(0, len(arr)-1,1):
while i < len(arr) - 1:

    if arr[i] == 0:
        for j in range(len(arr) - 1 , i, -1):
            arr[j] = arr[j - 1]
        arr[i + 1] = 0
    i = i + 2

else :
    i = i + 1

print(arr)