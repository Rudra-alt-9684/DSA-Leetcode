class Solution:
    def findMaxConsecutiveOnes(self, n: list[int]) -> int:
        c = 0
        m = 0

        for i in range(len(n)):
            if n[i] == 1:
                c += 1
                m = max(c, m)
            else:
                c = 0

        return m