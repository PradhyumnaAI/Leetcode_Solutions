class Solution:
    def replaceDigits(self, s: str) -> str:
        n = len(s)
        output = []
        for i in range (0,n,2):
            output.append(s[i])
            asc = ord(s[i]) - ord('a')
            if i+1<n:
                shift = int(s[i+1])
                shifted_s = chr(int(asc + shift)% 26 + ord('a'))
                output.append(shifted_s)
        
        return "".join(output)


        