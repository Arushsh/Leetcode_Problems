class Solution:
    def equalFrequency(self, word: str) -> bool:
        duct = {}
        for i in word:
            duct[i]= duct.get(i,0)+1
        print(duct)

        for i in duct:
            duct[i] -= 1

            res = [x for x in duct.values() if x > 0]

            if len(set(res)) == 1:
                return True

            duct[i] += 1

        return False
            