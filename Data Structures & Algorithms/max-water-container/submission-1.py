class Solution:
    # brute force 
    # def maxArea(self, heights: List[int]) -> int:
    #     max_area = 0
    #     for i in range (len(heights)):
    #         for j in range (i+1, len(heights)):
    #             width = j - i
    #             height = min(heights[i], heights[j])
    #             area = width * height
    #             max_area = max(area, max_area)
    #     return max_area

    """
    
    2 pointer approach 

    Time : O(n)
    space : O(1)

    """

    def maxArea(self, heights: List[int]) -> int:

        l, r = 0, len(heights) - 1
        max_area = 0

        while l < r:
            width = r - l
            height = min(heights[l], heights[r])
            area = width * height
            max_area = max(area, max_area)

            # if left is shorter move left and keep right steady
            if heights[l] <= heights[r]:
                l += 1
            else:
                r -= 1 
        return max_area           

