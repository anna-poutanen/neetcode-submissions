class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        allnums = {}
        for i, num in enumerate(nums):
            allnums[num] = i
        for i, num in enumerate(nums):
            x = target - num
            if x in allnums and i != allnums[x]:
                return [i, allnums[x]]