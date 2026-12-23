class Solution:
    def trap(self, height: List[int]) -> int:
        # all height in height >= 0
        # water can only be hold between two bars
        if not height: return 0
        res = 0
        l, r = 0, len(height) - 1
        # min(leftmax, rightmax) - h[i]
        leftmax = height[l]
        rightmax = height[r]
        while l < r:
            if leftmax <= rightmax:
                amount = leftmax - height[l]
                if amount > 0:
                    res += amount
                l += 1 
                leftmax = max(leftmax, height[l]) 
            else:
                amount = rightmax - height[r]
                if amount > 0:
                    res += amount
                r -= 1
                rightmax = max(rightmax, height[r])

        return res


        