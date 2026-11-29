class Solution:
    def carFleet(self, target: int, position: List[int], speed: List[int]) -> int:
        d = {}
        pairs = []
        time = []
        stack = []
        pairs = list((zip(position,speed)))
        pairs = sorted(pairs,reverse=True)
        for i in range(len(position)):
            stack.append((target - pairs[i][0]) / pairs[i][1])
            
            if len(stack) >=2 and stack[-1]<=stack[-2]:
                stack.pop()
            
        
        
        fleets = len(stack)
        return fleets
        