class Solution:
    def carFleet(self, target: int, position: List[int], speed: List[int]) -> int:
        stack = []
        pos_sp = sorted([(pos, sp) for pos, sp in zip(position, speed)], reverse=True)
        fleets = 0

        for pos, sp in pos_sp:
            t = (target - pos) / sp

            if not stack:
                stack.append(t)
                fleets += 1
            elif stack:
                if t > stack[-1]:
                    fleets += 1
                    stack.append(t)
                
            
        
        return fleets
            

        