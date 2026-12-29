class Solution:

    def encode(self, strs: List[str]) -> str:
        encoded_string = ''
        for string in strs:
            x = len(string)
            encoded_string += str(x)
            encoded_string += '#'
            encoded_string += string
        return encoded_string

    def decode(self, s: str) -> List[str]:
        decoded_strs = []
        i = 0
        n = len(s)
        while i < n:
            count = int(s[i])
            if i+1 < n and s[i+1] != '#':
                count = count * 10 + int(s[i+1])
                i += 1
            if i+1 < n and s[i+1] != '#':
                count = count * 10 + int(s[i+1])
                i += 1
            i += 2 #skip the hashtag
            cur_string = ''
            while count > 0 and i < n:
                cur_string += s[i]
                count -= 1
                i += 1
            decoded_strs.append(cur_string)
        return decoded_strs

