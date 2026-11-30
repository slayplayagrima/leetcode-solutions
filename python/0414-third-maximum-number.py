# LeetCode 414. Third Maximum Number
# https://leetcode.com/problems/third-maximum-number/
# Difficulty: Easy
# Language: Python3
# Submission: 2206584963
# Submitted: 2026-11-30 16:14:19 UTC
# Runtime: 0 ms, Memory: 19.7 MB

class Solution:
    def thirdMax(self, nums: list[int]) -> int:
        first= float('-inf')
        second = float('-inf')
        third = float('-inf')
        for i in nums:
            if i==first or i==second or i==third:
                continue
            elif i>first:
                third = second
                second = first
                first = i
            elif i>second:
                third = second
                second = i
            elif i>third:
                third = i
        if third==float('-inf'):
            return first
        else:
            return third
