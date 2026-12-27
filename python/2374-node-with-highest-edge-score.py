# LeetCode 2374. Node With Highest Edge Score
# https://leetcode.com/problems/node-with-highest-edge-score/
# Difficulty: Medium
# Language: Python3
# Submission: 2226066497
# Submitted: 2026-12-27 16:28:56 UTC
# Runtime: 170 ms, Memory: 33.6 MB

class Solution:
    def edgeScore(self, edges: list[int]) -> int:
        n=len(edges)
        weights = [0]*len(edges)
        for i in range(len(edges)):
            weights[edges[i]]+=i
        return max(range(n), key=lambda i:(weights[i],-i))

        
