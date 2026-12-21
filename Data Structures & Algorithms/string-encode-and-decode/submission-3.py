class Solution:
    def encode(self, strs: List[str]) -> str:
        output = ""
        for string in strs:
            output += str(len(string)) + '#' + string 
        return output

    def decode(self, s: str) -> List[str]:
        i = 0
        result = []
        while i < len(s):
            j = i
            while s[j] != '#':
                j += 1
            length = int(s[i:j])
            slice = s[j + 1:j + 1 + length]
            result.append(slice)
            i = j + 1 + length
        return result
        