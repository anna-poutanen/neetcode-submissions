class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        freq = {}
        for num in nums:
            if num in freq:
                freq[num] += 1
            else:
                freq[num] = 1

        #bucket sort
        buckets = []
        for i in range(len(nums) + 1):
            buckets.append([])
            #empty list of lists

        for num in freq:
            count = freq[num]
            buckets[count].append(num)

        final = []
        i = 0
        count = 1
        while i < k:
            for num in buckets[len(buckets)-count]:
                if i == k:
                    break
                final.append(num)
                i += 1
            count += 1
        return final
