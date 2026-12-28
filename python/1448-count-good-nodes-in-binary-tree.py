# LeetCode 1448. Count Good Nodes in Binary Tree
# https://leetcode.com/problems/count-good-nodes-in-binary-tree/
# Difficulty: Medium
# Language: Python3
# Submission: 2226378452
# Submitted: 2026-12-28 06:08:37 UTC
# Runtime: 135 ms, Memory: 31.8 MB

# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution:
    def goodNodes(self, root: TreeNode) -> int:
        def dfs(node,max_so_far):
            if not node:
                return 0
            if node.val >= max_so_far:
                count = 1
            else:
                count = 0
            new_max = max(node.val,max_so_far)
            count+= dfs(node.left,new_max)
            count+= dfs(node.right,new_max)
            return count
        return dfs(root,root.val)

