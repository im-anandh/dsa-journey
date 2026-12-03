# Problem: Contains Duplicate — https://leetcode.com/problems/contains-duplicate/
# Pattern: Sorting (hash set approach coming next)
# Idea: sort the array so equal numbers sit next to each other; compare neighbours
# Time: O(n log n) | Space: O(n) because sorted() makes a copy
from typing import List


class Solution:
    def containsDuplicate(self, nums: List[int]) -> bool:
        nums = sorted(nums)
        n = len(nums)
        for i in range(n - 1):
            if nums[i] == nums[i + 1]:
                return True
        return False