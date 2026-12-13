class Solution:
    def replaceDigits(self, s: str) -> str:
        res = ""
        val = 0
        for i in s:
            if i.isalpha():
                res += i
                val = ord(i)
            else:
                res += str(chr(val+int(i)))
        return res
 
