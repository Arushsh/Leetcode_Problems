class Solution:
    def minimumAverageDifference(self, nums: list[int]) -> int:
        n = len(nums)
        total = sum(nums)
        left = 0
        mini = float('inf')
        res = 0

        for i in range(n):
            left += nums[i]

            a = left // (i + 1)
            b = (total - left) // (n - i - 1) if i < n - 1 else 0

            diff = abs(a - b)

            if diff < mini:
                mini = diff
                res = i

        return res