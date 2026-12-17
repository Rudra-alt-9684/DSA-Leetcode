class Solution:
    def rotate(self, nums: list[int], k: int) -> None:
        k = k % len(nums)

        l = len(nums) - k

        la = nums[l:]
        fa = nums[:l]

        res = []

        for i in la:
            res.append(i)

        for i in fa:
            res.append(i)

        nums[:] = res