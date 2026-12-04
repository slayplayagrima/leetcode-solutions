# LeetCode 3884. First Matching Character From Both Ends
# https://leetcode.com/problems/first-matching-character-from-both-ends/
# Difficulty: Easy
# Language: Python3
# Submission: 2209536598
# Submitted: 2026-12-04 18:05:33 UTC
# Runtime: 0 ms, Memory: 19.1 MB

class Solution:
    def firstMatchingIndex(self, s: str) -> int:
        n = len(s)
        for i in range((n+1)//2):
            if s[i]==s[n-i-1]:
                return i
        return -1
