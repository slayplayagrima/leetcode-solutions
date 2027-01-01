# LeetCode 278. First Bad Version
# https://leetcode.com/problems/first-bad-version/
# Difficulty: Easy
# Language: Python3
# Submission: 2229545463
# Submitted: 2027-01-01 14:48:06 UTC
# Runtime: 55 ms, Memory: 19.2 MB

# The isBadVersion API is already defined for you.
# def isBadVersion(version: int) -> bool:

class Solution:
    def firstBadVersion(self, n: int) -> int:
        low = 1
        high = n
        while(low<=high):
            mid = (low+high)//2
            version = isBadVersion(mid)
            if version == False:
                low = mid+1
            elif version == True:
                if isBadVersion(mid-1)==False:
                    return mid
                else:
                    high = mid-1
       
        
