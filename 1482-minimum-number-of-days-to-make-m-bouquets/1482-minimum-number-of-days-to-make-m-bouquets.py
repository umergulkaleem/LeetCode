class Solution:
    def minDays(self, bloomDay: list[int], m: int, k: int) -> int:

        if m*k>len(bloomDay):
            return -1

        def can_make(day,m):
            flower = 0
            
            for b in bloomDay:
                if b<=day:
                    flower+=1
                    if flower == k:
                        m-=1
                        flower = 0
                else:
                    flower = 0
            return m<=0
        ans = 0
        l,r = 0,max(bloomDay)

        while l<=r:
            mid = l+(r-l)//2

            if can_make(mid,m):
                ans = mid
                r = mid-1
            else:
                l = mid+1
        return ans

        