class Solution:
    def countCollisions(self, directions: str) -> int:

        # stack = []
        # count = 0

        # for i in directions:
        #     print(stack,"prevstack")
        #     print(i,"curr")
        #     if not stack:
        #         stack.append(i)
        #         continue
        #     if stack and stack[-1] == "R":
        #         if i =="L":
        #             count+=2
        #             stack.pop()
        #         elif i == "S":
        #             count+=1
        #             stack.pop()
        #         else:
        #             stack.append(i)
        #     elif stack[-1] == "S":
        #         if i  == "L":
        #             count+=1
        #             stack.pop()

                
        #     print(count,"count")

        l,r  = 0,len(directions)-1

        while l<=r and directions[l]=="L":
            l+=1
        
        while r>=l and directions[r]=="R":
            r-=1

        res = 0

        for i in range(l,r+1):
            if directions[i] != "S":
                res+=1
        return res

        


        