class Solution:
    def majorityElement(self, n: list[int]) -> int:
        freq = {}

        for i in n:
            if i in freq:
                freq[i] += 1
            else:
                freq[i] = 1

        maximum = 0
        element = 0
        for key, value in freq.items():
            if value > maximum:
                maximum = value
                element = key

        return element