class Solution:
    def minimumRefill(self, plants: list[int], capacityA: int, capacityB: int) -> int:
        l=0
        refill=0
        r=len(plants)-1
        a=capacityA
        b=capacityB
        while l<r:
            if capacityA<plants[l]:
                capacityA=a
                refill+=1
            capacityA-=plants[l]
            l+=1
            if capacityB<plants[r]:
                capacityB=b
                refill+=1
            capacityB-=plants[r]
            r-=1
        if l == r:
            if capacityA >= capacityB:
                if capacityA < plants[l]:
                    refill += 1
            else:
                if capacityB < plants[r]:
                    refill += 1
        return refill