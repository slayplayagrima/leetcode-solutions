# LeetCode 1376. Time Needed to Inform All Employees
# https://leetcode.com/problems/time-needed-to-inform-all-employees/
# Difficulty: Medium
# Language: Python3
# Submission: 2224408045
# Submitted: 2026-12-25 07:18:01 UTC
# Runtime: 242 ms, Memory: 70.4 MB

class Solution:
    def numOfMinutes(self, n: int, headID: int, manager: list[int], informTime: list[int]) -> int:

        adj= [[] for _ in range(n)]
        for i in range(n):
            if manager[i]!=-1:
                adj[manager[i]].append(i)
        def dfs(node):
            if not adj[node]:
                return 0
            maxTime = 0 
            for c in adj[node]:
                maxTime = max(maxTime,dfs(c))
            return informTime[node]+maxTime
        return dfs(headID)
        
            
