import statistics
from typing import List

class Solution:
    def findMedianOfTwoSortedArrays(self, nums1: List[int], nums2: List[int]) -> float:
        combined = nums1 + nums2
        combined.sort()
        return statistics.median(combined)
