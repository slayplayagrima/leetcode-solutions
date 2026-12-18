# LeetCode 1603. Design Parking System
# https://leetcode.com/problems/design-parking-system/
# Difficulty: Easy
# Language: Python3
# Submission: 2219819869
# Submitted: 2026-12-18 12:32:55 UTC
# Runtime: 34 ms, Memory: 19.6 MB

class ParkingSystem:

    def __init__(self, big: int, medium: int, small: int):
        self.parking= {
            1: big,
            2: medium,
            3: small
        }

    def addCar(self, carType: int) -> bool:
        if self.parking[carType]>0:
            self.parking[carType]-=1
            return True
        return False


# Your ParkingSystem object will be instantiated and called as such:
# obj = ParkingSystem(big, medium, small)
# param_1 = obj.addCar(carType)
