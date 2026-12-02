# LeetCode 1202. Smallest String With Swaps
# https://leetcode.com/problems/smallest-string-with-swaps/
# Difficulty: Medium
# Language: Python3
# Submission: 2208115902
# Submitted: 2026-12-02 17:44:07 UTC
# Runtime: 108 ms, Memory: 43.7 MB


from collections import defaultdict

class Solution:
    def smallestStringWithSwaps(self, s: str, pairs: list[list[int]]) -> str:
        n = len(s)
        parent = list(range(n))
        def find(x):
            if parent[x] != x:
                parent[x] = find(parent[x])  
            return parent[x]
        def union(a, b):
            root_a = find(a)
            root_b = find(b)
            if root_a != root_b:
                parent[root_a] = root_b
        for a, b in pairs:
            union(a, b)
        groups = defaultdict(list)
        for i in range(n):
            root = find(i)
            groups[root].append(s[i])
        for root in groups:
            groups[root].sort(reverse=True)
        result = []
        for i in range(n):
            root = find(i)
            result.append(groups[root].pop())

        return "".join(result)
