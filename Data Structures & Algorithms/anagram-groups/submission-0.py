class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        strings = {}
        for s in strs:
            count = [0] * 26 
            for char in s:
                x = ord(char) - ord("a")
                count[x] += 1
            count = tuple(count)
            if count in strings:
                strings[count].append(s)
            else:
                strings[count] = [s]
        return list(strings.values())
            