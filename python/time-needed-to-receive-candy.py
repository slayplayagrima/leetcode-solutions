# LeetCode time-needed-to-receive-candy
# https://leetcode.com/problems/time-needed-to-receive-candy/
# Language: Python3
# Submission: 2210092505
# Submitted: 2026-12-05 15:11:53 UTC
# Runtime: 2 ms, Memory: 19.3 MB


class Solution:
    def candyDistribution(self, numAdults: int, numChildren: int) -> int:
        adults = numAdults
        children = numChildren + 1 
        time = 0
        while True:
            children_served = min(children, 8)
            adults_served = min(adults, 4)
            children_served += min(children - children_served,4 - adults_served)
            adults_served += min(adults - adults_served,8 - min(children, 8))
            if children_served == children:
                return time
            children -= children_served
            adults -= adults_served
            time += 5
