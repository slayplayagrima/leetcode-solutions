# LeetCode 1201. Ugly Number III
# https://leetcode.com/problems/ugly-number-iii/
# Difficulty: Medium
# Language: Python3
# Submission: 2207446544
# Submitted: 2026-12-01 19:13:05 UTC
# Runtime: 1 ms, Memory: 19.4 MB

from math import gcd
class Solution:
    def nthUglyNumber(self, n: int, a: int, b: int, c: int) -> int:
        def LCM(x,y):
            return (x // gcd(x,y)) * y
        ab = LCM(a,b)
        bc = LCM(b,c)
        ca = LCM(c,a)
        abc = LCM(ab, c)
        def count_ugly(x):
            return (
            x // a + x // b + x // c
            - x // ab - x // bc - x // ca
            + x // abc
        )
        low = 1
        high = min(a, b, c) * n
        while low < high:
            mid = (low + high) // 2
            if count_ugly(mid) >= n:
                high = mid
            else:
                low = mid + 1

        return low
        
