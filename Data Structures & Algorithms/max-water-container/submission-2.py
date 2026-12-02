class Solution:
    def maxArea(self, heights: list[int]) -> int:
        traped_water = 0
        l, r = 0, len(heights) - 1
        while l < r:
            high = min(heights[l], heights[r])
            width = r - l
            area = high * width
            traped_water = max(traped_water,area)
            cords = [l,r]
            if heights[l] < heights[r]:
                l += 1
            else:
                r -= 1

        return traped_water