class Solution:
    def maximumXor(self, s: str, t: str) -> str:
        zero=0
        one=0
        res=""
        for ch in t:
            if ch=="0":
                zero+=1
            else:
                one+=1
        for ch in s:
            if  ch=="0":
                if one>0:
                    one-=1
                    res+="1"
                else:
                    zero-=1
                    res+="0"
            elif ch=="1":
                if zero>0:
                    res+="1"
                    zero-=1
                else:
                    res+="0"
                    one-=1
        return res