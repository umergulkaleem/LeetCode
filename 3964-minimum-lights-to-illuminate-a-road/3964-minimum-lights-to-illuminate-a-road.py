class Solution:
    def minLights(self, lights: list[int]) -> int:
        # new = lights.copy()
        # res = 0
        # prev = lights[0]
        # for curr in range(1,len(lights)):
        #     if curr !=0 or prev!=0

        n = len(lights)
        diff = [0] * (n + 1)

        for i, val in enumerate(lights):
            if val > 0:
                left = max(0, i - val)
                right = min(n - 1, i + val)

                diff[left] += 1
                diff[right + 1] -= 1

        covered = [False] * n
        active = 0

        for i in range(n):
            active += diff[i]
            covered[i] = active > 0

        count = 0
        i = 0

        while i < n:
            if covered[i]:
                i += 1
            else:
                count += 1
                i += 3

        return count

            
            


        