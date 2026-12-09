class Solution:
    def mySqrt(self, x: int) -> int:
        if x<2:
            return x
        low=0
        high=x//2
        ans=1
        while low<=high:
            mid=low+(high-low)//2
            sqr=mid*mid
            if sqr==x:
                return mid
            elif sqr>x:
                high=mid-1
            else:
                ans=mid
                low=mid+1
        return ans
        # i=1
        # while i*i<=x:
        #     i+=1
        # return i-1