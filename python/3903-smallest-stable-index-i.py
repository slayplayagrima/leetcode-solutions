# LeetCode 3903. Smallest Stable Index I
# https://leetcode.com/problems/smallest-stable-index-i/
# Difficulty: Easy
# Language: Python3
# Submission: 2210971270
# Submitted: 2026-12-06 18:02:56 UTC
# Runtime: 22 ms, Memory: 19.2 MB

class Solution:
    def firstStableIndex(self, nums: list[int], k: int) -> int:
        n = len(nums)
        for i in range(n):
            maxValue = minValue = nums[i]
            for j in range(i):
                maxValue = max(maxValue, nums[j])
            for j in range(i + 1, n):
                minValue = min(minValue, nums[j])
            if maxValue - minValue <= k:
                return i
        return -1
