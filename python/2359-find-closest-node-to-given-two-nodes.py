# LeetCode 2359. Find Closest Node to Given Two Nodes
# https://leetcode.com/problems/find-closest-node-to-given-two-nodes/
# Difficulty: Medium
# Language: Python3
# Submission: 2226133434
# Submitted: 2026-12-27 18:04:27 UTC
# Runtime: 86 ms, Memory: 35.9 MB

class Solution:
    def closestMeetingNode(self, edges: list[int], node1: int, node2: int) -> int:
        n = len(edges)
        def get_distance(start):
            dist = [-1]*n
            step = 0
            node = start
            while node!=-1 and dist[node]==-1:
                dist[node]=step
                step+=1
                node = edges[node]
            return dist
        d1=get_distance(node1)
        d2=get_distance(node2)
        best_dist = float('inf')
        answer = -1
        for i in range(n):
            if d1[i]!=-1 and d2[i]!=-1:
                curr_dist = max(d1[i],d2[i])
                if curr_dist<best_dist:
                    best_dist = curr_dist
                    answer = i
        return answer
