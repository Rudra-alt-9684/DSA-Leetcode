class Solution:
    def intersection(self, n1: list[int], n2: list[int]) -> list[int]:
        f = {}
        res = []

        for i in n1:
            if i in f:
                f[i] += 1
            else:
                f[i] = 1

        for i in n2:
            if i in f:
                res.append(i)
                del f[i]

        return res