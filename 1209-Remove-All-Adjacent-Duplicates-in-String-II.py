class Solution:
    def removeDuplicates(self, s: str, k: int) -> str:
        n= len(s)
        stk=[]
        for i in range(0,n):
            c = s[i]
            if len(stk)==0:
                stk.append([c,1])
                continue
            if stk[-1][0]!=c:
                stk.append([c,1])
                continue
            if stk[-1][1]<k-1:
                p = stk[-1]
                stk.pop()
                stk.append([p[0],p[1]+1])
                continue
            else:
                stk.pop()
        res = ""
        while(len(stk)!=0):
            p = stk[-1]
            stk.pop()
            while(p[1]!=0):
                res+=p[0]
                p[1]-=1
        return res[::-1]