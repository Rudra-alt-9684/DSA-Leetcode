n = [0, 0, 1, 1, 1, 1, 2, 3, 3]

class Solution:
    def removeDuplicates(self, n: list[int]) -> int:
        res = []
        k = 0

        for i in range(len(n)):
            if i == 0 or n[i] != n[i-1]:
                k = 1
            else:
                k += 1

            if k <= 2:
                res.append(n[i])

        for i in range(len(res)):
            n[i] = res[i]

        return len(res)


s = Solution()
print(s.removeDuplicates(n))
print(n)