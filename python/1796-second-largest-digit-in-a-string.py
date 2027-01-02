# LeetCode 1796. Second Largest Digit in a String
# https://leetcode.com/problems/second-largest-digit-in-a-string/
# Difficulty: Easy
# Language: Python3
# Submission: 2230577611
# Submitted: 2027-01-02 17:52:11 UTC
# Runtime: 4 ms, Memory: 19.4 MB

class Solution:
    def secondHighest(self, s: str) -> int:
        arr = []
        for i in range(len(s)):
            if '0' <= s[i] <= '9':
                arr.append(s[i])    
        arr = sorted(set(arr))
        l = len(arr)
        if l < 2:
            return -1
        else:
            return int(arr[l - 2])
