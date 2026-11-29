class Solution:
    def isIsomorphic(self, s: str, t: str) -> bool:
        dicti1 = {}
        dicti2 = {}
        for i in range(len(s)):
            if s[i] not in dicti1:
                dicti1[s[i]]=i
            if t[i] not in dicti2:
                dicti2[t[i]]=i
            if dicti1[s[i]] != dicti2[t[i]]:
                return False
        return True