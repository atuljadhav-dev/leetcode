class Solution:
    def wateringPlants(self, plants: list[int], capacity: int) -> int:
        ans=0
        c=capacity
        for i ,val in enumerate(plants):
            ans+=1
            if c<val:
                c=capacity
                ans+=i*2
            c-=val
        return ans