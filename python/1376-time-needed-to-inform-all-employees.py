# LeetCode 1376. Time Needed to Inform All Employees
# https://leetcode.com/problems/time-needed-to-inform-all-employees/
# Difficulty: Medium
# Language: Python3
# Submission: 2224408331
# Submitted: 2026-12-25 07:18:34 UTC
# Runtime: 228 ms, Memory: 70.4 MB

class Solution:
    def numOfMinutes(self, n: int, headID: int, manager: list[int], informTime: list[int]) -> int:

        adj= [[] for _ in range(n)]
        for i in range(n):
            if manager[i]!=-1:
                adj[manager[i]].append(i)
        def dfs(id):
            if not adj[id]:
                return 0
            maxTime = 0 
            for c in adj[id]:
                maxTime = max(maxTime,dfs(c))
            return informTime[id]+maxTime
        return dfs(headID)
        
            
