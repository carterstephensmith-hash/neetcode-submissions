class Solution:
    def largestRectangleArea(self, heights: List[int]) -> int:
        stack = []
        area = 0
        for i,x in enumerate(heights):
            start = i
            while stack and stack[-1][1] > x:
                j,height = stack.pop()
                area = max(area, height * (i - j))
                start = j
            stack.append((start,x))
        for idx, height in stack:
            area = max(area, height * (len(heights) - idx))    
            
        return area