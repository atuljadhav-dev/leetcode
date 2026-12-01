class Solution:
    def uniqueOccurrences(self, arr: list[int]) -> bool:
        occ={}
        for i in arr:
            occ[i]=occ.get(i,0)+1
        # rep=[]
        # for i in occ.values():
        #     if i in rep:
        #         return False
        #     rep.append(i)
        # return True
        return len(occ.values())==len(set(occ.values()))