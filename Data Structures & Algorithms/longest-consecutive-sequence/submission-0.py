class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        numset = set(nums)
        maximum = 0
        for num in nums:
            if num + 1 not in numset:
                curmax = 1
                i = 1
                while (num - i) in numset:
                    curmax += 1
                    i += 1
                if curmax > maximum:
                    maximum = curmax
        return maximum
