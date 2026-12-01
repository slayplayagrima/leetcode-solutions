# LeetCode 1752. Check if Array Is Sorted and Rotated
# https://leetcode.com/problems/check-if-array-is-sorted-and-rotated/
# Difficulty: Easy
# Language: Python3
# Submission: 2206893680
# Submitted: 2026-12-01 04:58:15 UTC
# Runtime: 0 ms, Memory: 19 MB

class Solution:
    def check(self, nums: list[int]) -> bool:
        drop = 0
        n = len(nums)
        for i in range(n):
            if nums[i]>nums[(i+1)%n]:
                drop+=1
        if drop>1:
            return False
        return True
