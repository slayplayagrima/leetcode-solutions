# LeetCode 525. Contiguous Array
# https://leetcode.com/problems/contiguous-array/
# Difficulty: Medium
# Language: Python3
# Submission: 2224974995
# Submitted: 2026-12-26 06:33:38 UTC
# Runtime: 95 ms, Memory: 25.3 MB

class Solution:
    def findMaxLength(self, nums: List[int]) -> int:
        ones=0
        zeros=0
        dic = {0:-1}
        ans = 0
        for i in range(len(nums)):
            if nums[i]==0:
                zeros+=1
            else:
                ones+=1
            if (ones-zeros) in dic:
                ans = max(ans,i-dic[ones-zeros])
            else:
                dic[ones-zeros] = i
        return ans
