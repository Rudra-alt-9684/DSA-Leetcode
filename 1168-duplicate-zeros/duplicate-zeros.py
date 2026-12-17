class Solution:
    def duplicateZeros(self, arr: list[int]) -> None:
        res = []

        for i in range(len(arr)):
            res.append(arr[i])

            if arr[i] == 0:
                res.append(0)

        for i in range(len(arr)):
            arr[i] = res[i]

