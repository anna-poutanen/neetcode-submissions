class Solution:
    def productExceptSelf(self, nums: List[int]) -> List[int]:
        n = len(nums)
        i = 0
        firsthalf = []
        first = 1
        secondhalf = []
        second = 1
        final = []
        while i < n:
            firsthalf.append(first)
            secondhalf.append(second)
            first = first * nums[i]
            second = second * nums[n-i-1]
            i += 1
        for i, num in enumerate(nums):
            total = firsthalf[i] * secondhalf[n-i-1]
            final.append(total)
        return final
