# LeetCode 3870. Count Commas in Range
# https://leetcode.com/problems/count-commas-in-range/
# Difficulty: Easy
# Language: Python3
# Submission: 2219842639
# Submitted: 2026-12-18 13:19:23 UTC
# Runtime: 327 ms, Memory: 19 MB

class Solution:
    def countCommas(self, n: int) -> int:
        res = 0
        for a in range(1, n + 1):
            if a > 999:
                res += 1
        return res
