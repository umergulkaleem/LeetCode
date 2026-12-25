class Solution:

    def __init__(self, w: list[int]):
        self.prefix = [0]
        for weight in w:
            self.prefix.append(self.prefix[-1]+weight)
        

    def pickIndex(self) -> int:
        target = self.prefix[-1]*random.random()
        l,r = 0,len(self.prefix)
        while l<r:
            mid = (r+l)//2
            if self.prefix[mid]<=target:
                l = mid+1
            else:
                r = mid
        return l-1
        


# Your Solution object will be instantiated and called as such:
# obj = Solution(w)
# param_1 = obj.pickIndex()