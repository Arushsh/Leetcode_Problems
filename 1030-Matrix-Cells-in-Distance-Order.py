import numpy as np
class Solution:
    def allCellsDistOrder(self, rows: int, cols: int, rCenter: int, cCenter: int) -> list[list[int]]:
        res=[]
        for i in range(rows):
            for j in range(cols):
                dist = abs(i-rCenter)+abs(j-cCenter)
                res.append([dist,i,j])
        print(res)
        res.sort()

        result = [[i, j] for dist, i, j in res]
        print(result)
        return result
