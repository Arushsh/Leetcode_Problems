class Solution:
    def dailyTemperatures(self, temperatures: list[int]) -> list[int]:
        stk = []
        res=[0]*len(temperatures)
        # stk.append(temperatures[0])
        for i in range(len(temperatures)):
            while stk and temperatures[i] > temperatures[stk[-1]]:
                top = stk.pop()
                res[top] = i - top

            stk.append(i)
        return res


            