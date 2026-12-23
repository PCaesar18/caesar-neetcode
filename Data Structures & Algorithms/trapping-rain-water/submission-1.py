class Solution:
    def trap(self, height: List[int]) -> int:
        #monotonically decreasing stack of indices
        stack = []
        total_water = 0
        

        for right in range(len(height)):
            while stack and height[right] > height[stack[-1]]:
                bottom = stack.pop()

                if not stack:
                    break
                
                left = stack[-1]
                water_width = right - left -1
                water_height = min(height[left], height[right]) - height[bottom]

                total_water += water_width * water_height

            stack.append(right)
        return total_water 