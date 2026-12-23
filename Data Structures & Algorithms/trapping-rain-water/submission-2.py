class Solution:
    def trap(self, height: List[int]) -> int:
        if not height:
            return 0
        
        water = 0
        stack = []

        for right in range(len(height)):
            while stack and height[right] > height[stack[-1]]:
                bottom = stack.pop()

                if not stack:
                    break
                
                left = stack[-1]
                water_width = right - left - 1
                water_height = min(height[left], height[right]) - height[bottom]
                water += water_width * water_height 

            stack.append(right)
        return water 
        
        