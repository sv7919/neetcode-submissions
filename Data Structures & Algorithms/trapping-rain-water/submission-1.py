class Solution:
    def trap(self, height: List[int]) -> int:
        
        i, j = 0, len(height) - 1
        water = 0
        prefix, suffix = [0] * len(height), [0] * len(height)

        prefix[0] = height[0]
        for i in range(1, len(height)):
            prefix[i] = max(prefix[i - 1], height[i])
        
        suffix[len(height)-1] = height[len(height)-1]
        for i in range(len(height)-2, -1, -1):
            suffix[i] = max(suffix[i + 1], height[i])
            
        for i in range(len(height)):
            water += min(prefix[i] , suffix[i]) - height[i]

        return water
        



        