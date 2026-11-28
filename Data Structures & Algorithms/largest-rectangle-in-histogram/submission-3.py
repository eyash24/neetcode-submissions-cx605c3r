class Solution:
    def largestRectangleArea(self, heights: List[int]) -> int:
        stack = []
        rec_max = 0
        if len(heights) == 1:
            return heights[0]

        i = 0
        while i < len(heights):
            h = heights[i]
            l, r = i, i

            while l -1 >= 0 and heights[l-1] >= h:
                l -= 1
            
            while r +1 < len(heights) and heights[r+1] >= h:
                r += 1

            rec = (r - l +1)*h
            # print(i, l, r, h, rec)

            rec_max = max(rec_max, rec)

            k = 0
            while i+k < len(heights) and heights[i] == heights[i+k]:
                k += 1
            i = i+k
        
        return rec_max
            