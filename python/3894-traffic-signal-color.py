# LeetCode 3894. Traffic Signal Color
# https://leetcode.com/problems/traffic-signal-color/
# Difficulty: Easy
# Language: Python3
# Submission: 2226135586
# Submitted: 2026-12-27 18:07:45 UTC
# Runtime: 0 ms, Memory: 19.1 MB

class Solution:
    def trafficSignal(self, timer: int) -> str:
        if timer==0:
            return "Green"
        elif timer==30:
            return "Orange"
        elif timer>30 and timer<=90:
            return "Red"
        else:
            return "Invalid"
