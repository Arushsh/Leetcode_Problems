class Solution:
    def selfDividingNumbers(self, left: int, right: int) -> list[int]:
        res=[]
        for i in range(left,right+1):
            if len(str(i))<2:
                res.append(i)
            else:
                for j in str(i):
                    if int(j)==0:
                        break
                    if i%int(j)==0:
                        continue
                    else:
                        break
                else:
                    res.append(i)
        return res