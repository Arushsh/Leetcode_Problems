class Solution:
    def minDeletion(self, s: str, k: int) -> int:

        duct = {}
        for i in s:
            duct[i]= duct.get(i,0)+1
        res = [x for x in duct.values()]
        res.sort()
        d = len(set(s))-k
        if d<=0:
            return 0
        else:
            s=0
            for i in range(d):
                s=s+res[i]
            return s

        